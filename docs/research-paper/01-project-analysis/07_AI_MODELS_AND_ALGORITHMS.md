> Repository audit: 12 November 2026. Evidence is the current working tree, including pre-existing uncommitted changes. **Implemented** means a source path exists; it does not establish successful execution or clinical validity. **Partial** means a material behavior is missing or provisional. **Planned** means documentation/proposal only. **NOT VERIFIED** means evidence is insufficient. No secrets or personal records were inspected or reproduced. All paths below are repository-relative.

# AI models and algorithms

## Model responsibility and provenance

| Component | Implementation | Category and boundaries |
|---|---|---|
| ASR | `backend/main.py::get_whisper_model` loads Whisper `base` | Pretrained local inference; no Whisper training/fine-tuning found |
| Acoustic scorer | `speech_scoring_model/model.py::Wav2Vec2SpeechScorer` and backend counterpart | Project pooling/regression layers on pretrained `facebook/wav2vec2-base`; fine-tuning pipeline and local artifacts present |
| Face and pose | `backend/video_module/vision_features.py::get_face_landmarker`, `get_pose_landmarker` | Pretrained MediaPipe `.task` assets; no project training |
| Browser overlay | `frontend/src/modules/video/hooks/useFaceTracking.ts::useFaceTracking` | Pretrained BlazeFace/TF.js; distinct from server metrics |
| Text generation/advice | `backend/main.py::generate_custom_text_with_groq`, `evaluate_results_with_gemini` | External APIs, project prompts and fallback orchestration |
| Reference TTS | `backend/main.py::generate_tts` | External Edge synthesis and frontend browser synthesis fallback |
| Emotion | `aggregate_visual_session`, `generate_fusion_timeline` | Fixed outputs; no emotion model inference |

?In-house? describes project layers, training code, adapters and formulas; it does not mean the backbone was trained from scratch or all measurements are learned. Model inference success is NOT VERIFIED by this audit.

## Acoustic architecture and mathematics

`ScorerConfig` sets mono 16 kHz input and a 15-second cap. `Wav2Vec2SpeechScorer.forward` returns six standardized predictions and pooled embeddings. `AttentivePooling.forward` computes frame attention with Linear?Tanh?Linear, masks padding by interpolating the audio mask, applies softmax and sums weighted hidden states. The regression head is Linear(backbone hidden size?256), LayerNorm, GELU, Dropout(0.2), Linear(256?128), LayerNorm, GELU, Dropout(0.1), Linear(128?6). Head linear weights use Xavier initialization.

```mermaid
flowchart LR
 A[Waveform] --> B[16 kHz mono and crop]
 B --> C[Peak normalization]
 C --> D[Pretrained Wav2Vec2]
 D --> E[Masked attentive pooling]
 E --> F[256 to 128 to 6 head]
 F --> G[Inverse target scaling and clipping]
 G --> H[Rule composite and template advice]
```

Attention is `a_t=softmax(MLP(h_t))`, pooling is `z=sum_t a_t h_t`; target standardization is `(y_j-mu_j)/sigma_j`. `compute_loss` averages weighted SmoothL1 (beta=1) or MSE across batch/targets, with weights `[1,1.2,1.2,1,1.5,1.5]`. Attention is not validated event localization or a clinically established explanation.

Outputs are `[wpm, filler_count, stammer_count, pause_count, clarity, wer]`. `ParameterScaler.inverse_transform` clips all non-negative, clarity to 10 and WER to 1; counts remain continuous. The forward pass receives no reference text, so its `wer` is a learned proxy, not reference-conditioned transcription error. The service overwrites returned WER with jiwer WER when available **after** generating feedback and composite; it does not recompute those outputs.

## Training and deployed inference

`train.py::train` uses random row train/validation splitting (20% validation and seed 42 by default), train-only target scaler fitting, padded batches/masks, AdamW (head/pooling LR 1e-4; backbone 2e-5; weight decay 0.01), cosine annealing to 1e-6, gradient clipping at 1.0 and optional CUDA mixed precision. It freezes the full backbone for five epochs, then unfreezes it while retaining a frozen convolutional feature extractor. Dataclass default epochs=30; CLI default=25; history has 25 entries.

Training randomly crops long audio; validation and deployment take the first 15 seconds. Targets remain whole-recording labels after cropping, creating count/rate target mismatch. The seed controls row splitting but does not comprehensively seed torch/NumPy cropping/device randomness. No speaker/episode grouping is enforced.

`backend/ml_model/service.py::get_scorer_instance` explicitly selects CPU and caches one instance. Its checkpoint/scaler search selects the first existing candidates independently, potentially mixing runs. File availability does not prove compatibility. Backend inference aliases config modules and loads checkpoint objects with `weights_only=False` (older fallback supported). It instantiates a pretrained backbone before applying state dict, potentially requiring upstream cache/network assets. The binary checkpoint was not deserialized in this audit.

## Dataset construction and target validity

Current `dataset/metadata.csv` contains **37,370 rows**: UCLASS-labeled 4,712; LibriStutter-labeled 4,736; SEP-28k-labeled 27,922. All referenced paths exist locally. These checks do not establish unique speakers, integrity or licensing. Descriptive mirror folders coexist with numbered archives; the builder reads the numbered directories only.

| Builder in `speech_scoring_model/prepare_unified_dataset.py` | Target construction | Consequence |
|---|---|---|
| `process_archive_8` | Stammers=sum(Block,Prolongation,SoundRep,WordRep); fillers=Interjection; words=max(1,6.5?1.5r?0.5f); WPM=20?words; pauses=block presence; clarity=clipped(9.5?1.8r?0.8f); wer=clipped(r/words) | WPM, pauses, clarity and WER are constructed proxies |
| `process_archive_10` | Stammers=round(sum of four annotator-vote fields/2); fillers=Interjection votes; pauses=NaturalPause votes; words=max(1,7?1.4r?0.6f); quality/difficulty/stammer penalties for clarity; wer=clipped((r+0.5f)/words) | Votes are not event counts; counting semantics are mixed |
| `process_archive_9` | Timed non-STUTTER words; all positive labels/STUTTER counted as stammers; fillers=0; pauses from >0.6-second gaps; clarity=clipped(9.6?1.5r); wer=clipped(r/word count) | Interjections can enter stammers while fillers remain zero; definitions differ by source |

The builder skips missing audio, filters zero-frame recordings using `sf.info` and silently skips LibriStutter parse exceptions. ?Balanced? optional sampling is uniform `DataFrame.sample`, not stratification. The local LibriStutter README describes artificial stutters, a noncommercial license and annotation/audio mismatch history. These local statements require authoritative source/provenance checks. The claimed 37,625 total and six ?clinical ground truth? measurements are not supported by current metadata semantics.

`create_sample_dataset.py::generate_sample_dataset` generates harmonic tones, a silence gap and random labels; it is a smoke-test generator, not a speech benchmark. Its default can overwrite metadata; it was not run.

## Other models and algorithms

`align_words` uses SequenceMatcher anchors and greedy character similarity, same-initial bonus 0.12 and match threshold 0.40; inserted spoken words are omitted from highlighting while WER still counts them. No phonetic forced alignment exists. `evaluate_condition` parses comparison operators/conjunctions without Python eval.

Literal Groq generation candidates are `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `qwen/qwen3.8-27b`, `allam-2-7b`. Gemini helpers reference `gemini-2.5-flash`, `gemini-1.5-flash`, `gemini-2.0-flash` with helper-specific lists. Groq evaluation uses `openai/gpt-oss-120b`; video coaching uses `gemini-2.5-flash`. These are attempted identifiers, not independently verified available providers. No project LLM training, RAG or validated numeric LLM scoring was found.

`export_model.py::export_model` attempts TorchScript tracing and ONNX opset 14 with dynamic axes. No exported artifact/runtime benchmark was located. Export code does not prove optimization or production throughput. Backend and training packages duplicate model/config/dataset/inference logic and have divergent adapters; compatibility needs a single versioned artifact contract.
