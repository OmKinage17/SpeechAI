"""
Backend Service Adapter for SpeechAI FastAPI.
Provides in-house model evaluation with graceful fallback.
"""

import os
import sys
import logging
from typing import Optional, Dict, Any, Tuple

from ml_model.audio_windows import score_audio_in_windows

logger = logging.getLogger("speech_scorer_service")

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, "..", ".."))

CANDIDATE_CHECKPOINTS = [
    os.path.join(CURRENT_DIR, "checkpoints", "best_model.pt"),
    os.path.join(CURRENT_DIR, "..", "checkpoints", "best_model.pt"),
    os.path.join(PROJECT_ROOT, "checkpoints", "best_model.pt")
]

CANDIDATE_SCALERS = [
    os.path.join(CURRENT_DIR, "checkpoints", "scaler.json"),
    os.path.join(CURRENT_DIR, "..", "checkpoints", "scaler.json"),
    os.path.join(PROJECT_ROOT, "checkpoints", "scaler.json")
]

_global_scorer_instance = None
MODULE1_ML_DURATION_SECONDS = 180

def find_checkpoint_and_scaler() -> Tuple[Optional[str], Optional[str]]:
    for ckpt in CANDIDATE_CHECKPOINTS:
        if os.path.exists(ckpt):
            for sc in CANDIDATE_SCALERS:
                if os.path.exists(sc):
                    return ckpt, sc
    return None, None

def is_local_model_available() -> bool:
    ckpt, sc = find_checkpoint_and_scaler()
    return ckpt is not None and sc is not None

def get_scorer_instance():
    global _global_scorer_instance
    if _global_scorer_instance is not None:
        return _global_scorer_instance
        
    ckpt, sc = find_checkpoint_and_scaler()
    if ckpt and sc:
        try:
            from ml_model.inference import SpeechScorerInference
            logger.info(f"Loading In-house Trained Speech Scorer from {ckpt}...")
            _global_scorer_instance = SpeechScorerInference(
                checkpoint_path=ckpt,
                scaler_path=sc,
                device="cpu"
            )
            logger.info("Successfully loaded in-house Speech Scorer model.")
            return _global_scorer_instance
        except Exception as e:
            logger.warning(f"Could not initialize local speech scorer: {e}")
            return None
    return None


async def evaluate_speech_with_inhouse_model_result(
    audio_path: str,
    transcript: str,
    target_sentence: Optional[str] = None,
    wer: Optional[float] = None
) -> Tuple[
    Optional[str],
    str,
    Optional[Dict[str, float]],
    Optional[float],
    Optional[Dict[str, float]]
]:
    """
    Scores up to the first minute in model-sized chunks and returns feedback and scores.
    Returns:
        (feedback_text, source_name, predicted_parameters, composite_score, sub_scores)
    """
    scorer = get_scorer_instance()
    if scorer is None:
        return None, "model_not_found", None, None, None
        
    try:
        results = score_audio_in_windows(
            audio_path,
            scorer,
            max_duration_sec=MODULE1_ML_DURATION_SECONDS,
            temp_dir=os.path.dirname(os.path.abspath(audio_path)),
            window_seconds=MODULE1_ML_DURATION_SECONDS,
        )
        if not results["windows"]:
            raise ValueError("No audio frames available for in-house model scoring")
        window = results["windows"][0]
        params = window["parameters"]
        
        if wer is not None:
            params["wer"] = round(float(wer), 3)
            
        feedback_lines = scorer.generate_feedback(params)
        feedback_str = (
            f"Assessment: Composite fluency score is {window['composite_fluency_score']}/10. "
            "Actionable Suggestions:\n" + "\n".join(f"- {tip}" for tip in feedback_lines[:3])
        )
        
        return (
            feedback_str,
            "In-House Speech Scorer",
            params,
            float(window["composite_fluency_score"]),
            window["sub_scores"],
        )
    except Exception as e:
        logger.error(f"In-house speech model inference error: {e}")
        return None, "model_error", None, None, None


async def evaluate_speech_with_inhouse_model(
    audio_path: str,
    transcript: str,
    target_sentence: Optional[str] = None,
    wer: Optional[float] = None
) -> Tuple[Optional[str], str, Optional[Dict[str, float]]]:
    """Compatibility wrapper returning the original three-value service response."""
    feedback, source, params, _, _ = await evaluate_speech_with_inhouse_model_result(
        audio_path=audio_path,
        transcript=transcript,
        target_sentence=target_sentence,
        wer=wer,
    )
    return feedback, source, params
