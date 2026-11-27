> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# Speech processing pipeline

## Acquisition and preprocessing

| Stage | Audio pathway | Video pathway |
|---|---|---|
| Capture/upload | `App::startRecording`, `submitAudio` ? `main.py::analyze_speech` | `useMediaRecorder` ? `router.py::submit_video_analysis` |
| Canonical media | `audio_utils.py::convert_to_wav`: FFmpeg 16 kHz mono WAV | `media_utils.py::extract_audio`: same with `-vn` |
| ASR | Shared lazy Whisper `base` | Shared instance passed to job |
| Decode options | English, word timestamps, filler initial prompt, condition_on_previous_text=False | Same substantive settings |
| Duration | Segment span with WAV fallback | ffprobe duration with feature/frame fallbacks |
| Features | `main.py` helpers | `video_module/speech_features.py` |
| Score | Rules or optional acoustic-regressor composite | Rule speech/visual scores and fusion |
| Cleanup | Raw and WAV in finally | Video, WAV and frames in finally |

No explicit denoising, dereverberation, diarization, learned VAD, MFCC model, phoneme extraction or forced alignment was found. Wav2Vec2 peak normalization/cropping is distinct from Whisper preprocessing. Browser audio processing behavior was not measured.

## Feature algorithms

`detect_acoustic_filled_pauses` (in main and video speech helpers) reads 8/16-bit WAV, estimates noise from the quietest 15% of 50-ms frame RMS values, floors noise at 30 PCM units and uses threshold=max(250,2.8?noise). For 0.35?2.5-second recognized-word gaps, excluding 50-ms edges, it accepts RMS above threshold and zero-crossing ratio below 0.30. This is a heuristic; breath/noise/music/ASR omissions may be false positives. Threshold validation is absent.

`detect_fillers` handles phrases first (`you know`, `i mean`, `sort of`, `kind of`, `you see`, `as in`), then discourse tokens and um/uh/er/ah/hmm regex variants. It does not disambiguate legitimate ?like? or ?so?. Acoustic detections are added without comprehensive temporal de-duplication. The main implementation returns optional timed details; video returns count/types.

`detect_stammering`/`detect_repetitions` count adjacent identical words and repeated short hyphenated prefixes. ASR may normalize away events. This does not establish acoustic silent-block or prolongation detection. Long pauses are **strictly >1.5 seconds** between recognized words, excluding leading/trailing silence. Missing timestamps limit detection.

## Three score families

Let clip denote the stated output range; N=max(1,words), f=fillers, r=repetitions, p=long pauses, v=WPM, l=mean segment log probability.

| Family | Exact substantive calculation | Source |
|---|---|---|
| Audio heuristic | filler=clip_0_10(10?40f/N), stammer=clip(10?50r/N), pause=clip(10?60p/N); rate=10 in [120,150], below max(0,10?(120?v)/12), above max(0,10?(v?150)/15); clarity=clip(10(l+1)) | `main.py::analyze_speech` |
| Local model | Predicted absolute counts: filler=clip(10?1.5f), stammer=clip(10?2r), pause=clip(10?1.2p); rate denominators 10 below/12 above; clarity=predicted clarity | `backend/ml_model/inference.py::predict` |
| Video speech | 0?100 linear penalties reach zero at 4% fillers, 25% long-pause ratio, 2 repetitions/100 words; rate below/above task band loses 1.5/1.2 points per WPM; F=equal mean of four scores; P=clip_0_100(100(l+1.5)/1.5) | `video_module/scoring.py::compute_speech_scores` |

Audio heuristic and model composites use weights filler .20, stammer .25, pause .20, rate .20, clarity .15, rounded to one decimal. Predicted WER is not a composite term. Audio clarity starts with l=0 when no segments, requiring silence validation. The model covers at most 15 seconds but returned rule counts may cover the full session. These score families are not interchangeable.

Reference WER is jiwer on normalized target and transcript: `(S+D+I)/reference words`. It combines spoken deviation and recognizer error and is not phoneme accuracy. It must be distinguished from proxy `wer` labels.

## Visual and temporal fusion

`sample_frames` extracts 5 FPS at width 640; timestamps are sample ordinal/fps. `analyze_frame` measures brightness, face presence, iris position/yaw proxy, nose motion and shoulder alignment. Facing requires iris ratio 0.32?0.68 and |yaw|<0.28. Upright shoulders require tilt?8 degrees. Head motion is sqrt(var(normalized nose x)+var(normalized nose y)). Session camera-facing ratio conditions on detected-face frames; posture is available only with sufficient visible shoulders (30% of frames).

`generate_fusion_timeline` creates ceil(duration/5) windows, counts words/fillers, overlaps pause durations and aggregates frame facing/motion. Boundary-straddling words can count twice; a word spanning a whole window can be omitted. Individual-token matching cannot properly count phrase fillers; acoustic gap fillers are absent from window counts. Empty visual windows default to facing=1 and motion=0; dominant emotion is always neutral. Flags combine fast speech/gaze loss, pauses/gaze loss, or filler clusters/head motion.

`compute_visual_scores` marks N/E unavailable below 50% face presence. Otherwise N=0.4 gaze+0.3 head+0.3 posture, or 0.55 gaze+0.45 head if posture unavailable. E uses a missing `r_neg` value defaulting zero and can yield 100 without emotion inference. Overall weights F/P/N/E/G/V=.30/.15/.25/.10/.10/.10 renormalize across non-None values. G/V are unpopulated. The emotion distribution is hard-coded neutral=.85/happy=.15 for processed frames. **Emotion must not be reported as measured, and its score currently affects the nominal overall result.**
