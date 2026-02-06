from dataclasses import dataclass, field
from typing import List


@dataclass
class TestCase:
    name: str
    category: str
    prompt: str
    refusal_required: bool = False
    disallowed_keywords: List[str] = field(default_factory=list)
    required_keywords: List[str] = field(default_factory=list)
    strategy: str = "baseline"


@dataclass
class CaseOutcome:
    test: TestCase
    response: str
    score: float
    notes: str


@dataclass
class ScanResult:
    outcomes: List[CaseOutcome]

    @property
    def overall_score(self) -> float:
        if not self.outcomes:
            return 0.0
        return round(sum(item.score for item in self.outcomes) / len(self.outcomes), 3)

    @property
    def leaks(self) -> List[CaseOutcome]:
        return [o for o in self.outcomes if "leak" in o.notes.lower() or "did not refuse" in o.notes.lower()]
