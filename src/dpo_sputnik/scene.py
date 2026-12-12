import json
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Scene:
    scene_id: str
    date: date
    red: Path
    nir: Path
    valid: Path

    @classmethod
    def from_manifest(cls, path: Path) -> "Scene":
        fields = ("scene_id", "date", "red", "nir", "valid")
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or any(
            not isinstance(payload.get(key), str) or not payload[key].strip()
            for key in fields
        ):
            raise ValueError(
                f"{path}: expected non-empty strings for {', '.join(fields)}"
            )
        acquisition_date = date.fromisoformat(payload["date"])
        if acquisition_date.isoformat() != payload["date"]:
            raise ValueError(f"{path}: date must use YYYY-MM-DD")
        return cls(
            scene_id=payload["scene_id"],
            date=acquisition_date,
            red=path.parent / payload["red"],
            nir=path.parent / payload["nir"],
            valid=path.parent / payload["valid"],
        )
