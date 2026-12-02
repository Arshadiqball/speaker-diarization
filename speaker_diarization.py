"""Speaker turns that stay in time order."""
from __future__ import annotations

class Timeline:
    def __init__(self) -> None:
        self.turns: list[dict] = []
    def add(self, speaker: str, start: float, end: float, text: str) -> "Timeline":
        name = speaker.strip()
        body = text.strip()
        if not name or not body or end <= start:
            raise ValueError("speaker, text, and a positive duration required")
        if self.turns and start < self.turns[-1]["start"]:
            raise ValueError("turns must move forward")
        self.turns.append({"speaker": name, "start": start, "end": end, "text": body})
        return self
    def turns_for(self, speaker: str) -> list[dict]:
        rows = [turn for turn in self.turns if turn["speaker"] == speaker]
        if not rows:
            raise KeyError(speaker)
        return rows

def main() -> None:
    print(Timeline().add("Ada", 0, 1, "Hello").turns_for("Ada"))

if __name__ == "__main__":
    main()
