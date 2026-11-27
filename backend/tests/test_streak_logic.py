import os
import sys
import uuid
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import main

if main.db is None:
    raise RuntimeError("MongoDB connection unavailable; cannot run streak tests")

users_collection = main.db["users"]

def test_streaks():
    test_user = f"test_user_streak_verification_{uuid.uuid4().hex}"
    fixed_now = datetime(2026, 11, 27, tzinfo=timezone.utc)

    try:
        with patch("main.utc_now", return_value=fixed_now):
            streak = main.update_user_streak(test_user)
            print(f"Case A (First practice) - Expected: 1, Got: {streak}")
            assert streak == 1, "First practice streak should be 1"

            streak = main.update_user_streak(test_user)
            print(f"Case B (Same day practice) - Expected: 1, Got: {streak}")
            assert streak == 1, "Same day practice should not increment streak"

            yesterday = (fixed_now - timedelta(days=1)).strftime("%Y-%m-%d")
            users_collection.update_one(
                {"_id": test_user},
                {"$set": {"last_practice_date": yesterday, "streak_count": 1}}
            )
            streak = main.update_user_streak(test_user)
            print(f"Case C (Consecutive days practice) - Expected: 2, Got: {streak}")
            assert streak == 2, "Consecutive days practice should increment streak"

            three_days_ago = (fixed_now - timedelta(days=3)).strftime("%Y-%m-%d")
            users_collection.update_one(
                {"_id": test_user},
                {"$set": {"last_practice_date": three_days_ago, "streak_count": 2}}
            )
            streak = main.update_user_streak(test_user)
            print(f"Case D (Missed days practice) - Expected: 1, Got: {streak}")
            assert streak == 1, "Missed days practice should reset streak to 1"

        print("Verification completed successfully! All assertions passed.")
    finally:
        users_collection.delete_one({"_id": test_user})

if __name__ == "__main__":
    test_streaks()
