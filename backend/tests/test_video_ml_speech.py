import os
import tempfile
import wave

from ml_model.audio_windows import score_audio_in_windows


class FakeScorer:
    def predict(self, audio_path):
        with wave.open(audio_path, "rb") as audio_file:
            duration = audio_file.getnframes() / audio_file.getframerate()
        count = duration / 15
        return {
            "parameters": {
                "wpm": 120.0,
                "filler_count": count,
                "stammer_count": count / 2,
                "pause_count": count / 4,
                "clarity": 8.0,
                "wer": 0.1,
            },
            "composite_fluency_score": 8.0,
            "sub_scores": {"rate_score": 8.0},
        }


def _create_silent_wav(path, duration_seconds):
    sample_rate = 16000
    with wave.open(path, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(b"\0\0" * sample_rate * duration_seconds)


def test_audio_predictions_are_aggregated_in_one_minute_windows():
    with tempfile.TemporaryDirectory() as temp_dir:
        audio_path = os.path.join(temp_dir, "audio.wav")
        _create_silent_wav(audio_path, 70)

        result = score_audio_in_windows(audio_path, FakeScorer(), temp_dir=temp_dir)

    assert result["available"] is True
    assert result["chunk_seconds"] == 15
    assert result["window_seconds"] == 60
    assert len(result["windows"]) == 2
    assert result["windows"][0]["duration_sec"] == 60.0
    assert result["windows"][0]["chunk_count"] == 4
    assert result["windows"][0]["parameters"]["filler_count"] == 4.0
    assert result["windows"][1]["duration_sec"] == 10.0
    assert result["windows"][1]["chunk_count"] == 1
    assert result["windows"][1]["parameters"]["filler_count"] == 0.67


def test_audio_predictions_can_be_limited_to_three_minutes():
    with tempfile.TemporaryDirectory() as temp_dir:
        audio_path = os.path.join(temp_dir, "audio.wav")
        _create_silent_wav(audio_path, 190)

        result = score_audio_in_windows(
            audio_path,
            FakeScorer(),
            max_duration_sec=180,
            temp_dir=temp_dir,
            window_seconds=180,
        )

    assert len(result["windows"]) == 1
    assert result["window_seconds"] == 180
    assert result["windows"][0]["duration_sec"] == 180.0
    assert result["windows"][0]["chunk_count"] == 12


if __name__ == "__main__":
    test_audio_predictions_are_aggregated_in_one_minute_windows()
    test_audio_predictions_can_be_limited_to_three_minutes()
    print("Module 2 ML speech aggregation test passed.")
