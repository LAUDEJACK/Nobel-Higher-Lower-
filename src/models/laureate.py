from typing import Dict, List, Any

class Award:
    def __init__(self, category: Dict[str, str], year: int, rationale: Dict[str, str]):
        self.category = category
        self.year = year
        self.rationale = rationale

    def to_dict(self, lang: str = "en") -> Dict[str, Any]:
        """Returns award data formatted in the selected language."""
        selected_lang = lang if lang in ["en", "pt"] else "en"
        return {
            "category": self.category.get(selected_lang, self.category.get("en", "")),
            "year": self.year,
            "rationale": self.rationale.get(selected_lang, self.rationale.get("en", ""))
        }


class Laureate:
    def __init__(
        self,
        laureate_id: int,
        name: str,
        image_slug: str,
        total_prizes: int,
        bio: Dict[str, str],
        prizes: List[dict]
    ):
        self.id = laureate_id
        self.name = name
        self.image_slug = image_slug
        self.total_prizes = total_prizes
        self.bio = bio
        self.prizes = [Award(**p) for p in prizes]

    def to_dict(self, lang: str = "en") -> Dict[str, Any]:
        """Serializes the scientist object for the web API response based on language."""
        selected_lang = lang if lang in ["en", "pt"] else "en"
        return {
            "id": self.id,
            "name": self.name,
            "image_slug": self.image_slug,
            "total_prizes": self.total_prizes,
            "bio": self.bio.get(selected_lang, self.bio.get("en", "")),
            "prizes": [prize.to_dict(selected_lang) for prize in self.prizes]
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """Factory method to build a Laureate instance from dataset dictionary."""
        return cls(
            laureate_id=data["id"],
            name=data["name"],
            image_slug=data["image_slug"],
            total_prizes=data["total_prizes"],
            bio=data["bio"],
            prizes=data["prizes"]
        )