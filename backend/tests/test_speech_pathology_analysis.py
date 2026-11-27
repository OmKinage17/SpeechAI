import os
import sys
from fastapi.testclient import TestClient

# Add backend dir to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import asyncio
from unittest.mock import AsyncMock, patch
from main import app, evaluate_results_with_gemini

client = TestClient(app)

def test_speech_pathology_analysis():
    print("Testing Speech Pathologist AI feedback integration with Gemini API in /analyze/speech...")
    assert app is not None
    
    # Test evaluate_results_with_gemini directly
    eval_text, source = asyncio.run(evaluate_results_with_gemini(
        transcript="Um, today I will talk about, uh, our project and its benefits.",
        wpm=105.0,
        filler_count=2,
        filler_words_found=["um", "uh"],
        stammer_events=0,
        long_pauses=1
    ))
    
    assert eval_text is not None and len(eval_text) > 10
    print(f"Evaluator Provider: {source}")
    print(f"Gemini Evaluation & Suggestions:\n{eval_text}")
    print("[SUCCESS] Speech Pathologist AI feedback integration verified.")

def test_inhouse_score_is_returned_for_session_scoring():
    expected_sub_scores = {
        "filler_score": 8.5,
        "stammer_score": 9.0,
        "pause_score": 8.0,
        "rate_score": 7.5,
        "clarity_score": 8.0,
    }
    with patch("main.is_local_model_available", return_value=True), patch(
        "main.evaluate_speech_with_inhouse_model_result",
        new=AsyncMock(return_value=(
            "Model feedback",
            "In-House Speech Scorer",
            {"wpm": 130.0},
            8.2,
            expected_sub_scores,
        )),
    ):
        result = asyncio.run(evaluate_results_with_gemini(
            transcript="Sample speech",
            wpm=130.0,
            filler_count=0,
            filler_words_found=[],
            stammer_events=0,
            long_pauses=0,
            wav_path="sample.wav",
            include_model_score=True,
        ))

    assert result == (
        "Model feedback",
        "In-House Speech Scorer",
        8.2,
        expected_sub_scores,
    )

if __name__ == "__main__":
    test_speech_pathology_analysis()
    test_inhouse_score_is_returned_for_session_scoring()
