import os
import tempfile
import wave
from typing import Any, Dict, List, Optional

MODEL_CHUNK_SECONDS = 15
ML_WINDOW_SECONDS = 60
COUNT_PARAMETERS = {"filler_count", "stammer_count", "pause_count"}


def score_audio_in_windows(
    audio_path: str,
    scorer: Any,
    max_duration_sec: Optional[int] = None,
    temp_dir: Optional[str] = None,
    window_seconds: int = ML_WINDOW_SECONDS,
) -> Dict[str, Any]:
    """Score 15-second audio slices and aggregate predictions into 60-second windows."""
    if temp_dir:
        os.makedirs(temp_dir, exist_ok=True)
    window_chunks: Dict[int, List[Dict[str, Any]]] = {}

    with wave.open(audio_path, "rb") as source:
        params = source.getparams()
        if params.nchannels != 1 or params.sampwidth != 2 or params.framerate != 16000:
            raise ValueError("ML scoring requires 16 kHz mono 16-bit PCM WAV audio")

        sample_rate = params.framerate
        chunk_frames = MODEL_CHUNK_SECONDS * sample_rate
        total_frames = params.nframes
        if max_duration_sec is not None:
            total_frames = min(total_frames, max_duration_sec * sample_rate)

        with tempfile.TemporaryDirectory(prefix="ml_chunks_", dir=temp_dir) as chunk_dir:
            for chunk_index, start_frame in enumerate(range(0, total_frames, chunk_frames)):
                frames_to_read = min(chunk_frames, total_frames - start_frame)
                source.setpos(start_frame)
                audio_frames = source.readframes(frames_to_read)
                chunk_path = os.path.join(chunk_dir, f"chunk_{chunk_index}.wav")
                with wave.open(chunk_path, "wb") as chunk_file:
                    chunk_file.setparams(params._replace(nframes=frames_to_read))
                    chunk_file.writeframes(audio_frames)

                prediction = scorer.predict(chunk_path)
                start_sec = start_frame / sample_rate
                duration_sec = frames_to_read / sample_rate
                window_index = int(start_sec // window_seconds)
                window_chunks.setdefault(window_index, []).append({
                    "duration_sec": duration_sec,
                    "parameters": prediction["parameters"],
                    "composite_fluency_score": float(prediction["composite_fluency_score"]),
                    "sub_scores": prediction["sub_scores"],
                })

    windows = []
    for window_index, chunks in sorted(window_chunks.items()):
        total_duration = sum(chunk["duration_sec"] for chunk in chunks)
        parameter_names = chunks[0]["parameters"].keys()
        parameters = {}
        for name in parameter_names:
            if name in COUNT_PARAMETERS:
                value = sum(float(chunk["parameters"].get(name, 0.0)) for chunk in chunks)
            else:
                value = sum(
                    float(chunk["parameters"].get(name, 0.0)) * chunk["duration_sec"]
                    for chunk in chunks
                ) / total_duration
            parameters[name] = round(value, 2)

        sub_score_names = chunks[0]["sub_scores"].keys()
        sub_scores = {
            name: round(
                sum(
                    float(chunk["sub_scores"].get(name, 0.0)) * chunk["duration_sec"]
                    for chunk in chunks
                ) / total_duration,
                1,
            )
            for name in sub_score_names
        }
        composite_score = sum(
            chunk["composite_fluency_score"] * chunk["duration_sec"]
            for chunk in chunks
        ) / total_duration
        start_sec = window_index * window_seconds

        windows.append({
            "start_sec": float(start_sec),
            "end_sec": round(start_sec + total_duration, 2),
            "duration_sec": round(total_duration, 2),
            "chunk_count": len(chunks),
            "parameters": parameters,
            "composite_fluency_score": round(composite_score, 1),
            "sub_scores": sub_scores,
        })

    return {
        "available": True,
        "window_seconds": window_seconds,
        "chunk_seconds": MODEL_CHUNK_SECONDS,
        "windows": windows,
    }
