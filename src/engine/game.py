import json
import os
import random
from typing import List, Dict, Any, Tuple, Optional
from src.models.laureate import Laureate

class GameEngine:
    def __init__(self, data_path: str):
        self.data_path = data_path
        self.laureates: List[Laureate] = []
        self.load_data()

    def load_data(self) -> None:
        """Loads laureates from the JSON dataset."""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Dataset not found at {self.data_path}")

        with open(self.data_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            self.laureates = [Laureate.from_dict(item) for item in data]

    def get_all_laureates(self, lang: str = "en") -> List[Dict[str, Any]]:
        """Returns all laureates serialized for the 'Learn' page in the chosen language."""
        return [laureate.to_dict(lang) for laureate in self.laureates]

    def get_laureate_by_id(self, laureate_id: int) -> Optional[Laureate]:
        """Finds a scientist by their unique ID."""
        for laureate in self.laureates:
            if laureate.id == laureate_id:
                return laureate
        return None

    def get_random_pair(self, lang: str = "en") -> Tuple[Dict[str, Any], Dict[str, Any]]:
        """Selects two distinct scientists for a new game round."""
        candidate_a, candidate_b = random.sample(self.laureates, 2)
        return candidate_a.to_dict(lang), candidate_b.to_dict(lang)

    def get_next_challenger(self, current_id: int, lang: str = "en") -> Dict[str, Any]:
        """Selects a new opponent different from the current scientist."""
        available = [l for l in self.laureates if l.id != current_id]
        new_challenger = random.choice(available)
        return new_challenger.to_dict(lang)

    def evaluate_answer(
        self,
        scientist_a_id: int,
        scientist_b_id: int,
        choice: str,
        lang: str = "en"
    ) -> Dict[str, Any]:
        """
        Validates the player's choice ('h', 'l', 'e') and returns details for both scientists.
        """
        scientist_a = self.get_laureate_by_id(scientist_a_id)
        scientist_b = self.get_laureate_by_id(scientist_b_id)

        if not scientist_a or not scientist_b:
            raise ValueError("Invalid scientist ID provided.")

        user_choice = choice.lower().strip()
        is_higher = scientist_b.total_prizes > scientist_a.total_prizes
        is_lower = scientist_b.total_prizes < scientist_a.total_prizes
        is_equal = scientist_b.total_prizes == scientist_a.total_prizes

        is_correct = (
            (user_choice == 'h' and is_higher) or
            (user_choice == 'l' and is_lower) or
            (user_choice == 'e' and is_equal)
        )

        return {
            "is_correct": is_correct,
            "scientist_a": scientist_a.to_dict(lang),
            "scientist_b": scientist_b.to_dict(lang)
        }