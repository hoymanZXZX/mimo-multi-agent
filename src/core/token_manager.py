"""Token budget management and allocation."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class TokenAllocation:
    """Token allocation for an agent or team."""
    entity_id: str
    allocated: int
    consumed: int = 0

    @property
    def remaining(self) -> int:
        return self.allocated - self.consumed

    @property
    def usage_pct(self) -> float:
        return (self.consumed / self.allocated * 100) if self.allocated > 0 else 0


class TokenManager:
    """
    Global token budget manager.

    Manages token allocation across agents, teams, and workflows
    with real-time tracking and budget enforcement.
    """

    def __init__(self, monthly_budget: int = 1_600_000_000):
        self.monthly_budget = monthly_budget
        self.allocations: dict[str, TokenAllocation] = {}
        self.total_consumed = 0

    def allocate(self, entity_id: str, tokens: int) -> TokenAllocation:
        """Allocate tokens to an entity."""
        alloc = TokenAllocation(entity_id=entity_id, allocated=tokens)
        self.allocations[entity_id] = alloc
        return alloc

    def consume(self, entity_id: str, tokens: int) -> bool:
        """Record token consumption. Returns False if over budget."""
        alloc = self.allocations.get(entity_id)
        if not alloc:
            return False
        if alloc.consumed + tokens > alloc.allocated:
            return False
        alloc.consumed += tokens
        self.total_consumed += tokens
        return True

    def get_entity_usage(self, entity_id: str) -> Optional[dict]:
        """Get usage stats for an entity."""
        alloc = self.allocations.get(entity_id)
        if not alloc:
            return None
        return {
            "entity_id": alloc.entity_id,
            "allocated": alloc.allocated,
            "consumed": alloc.consumed,
            "remaining": alloc.remaining,
            "usage_pct": round(alloc.usage_pct, 1),
        }

    def get_global_stats(self) -> dict:
        return {
            "monthly_budget": self.monthly_budget,
            "total_consumed": self.total_consumed,
            "total_remaining": self.monthly_budget - self.total_consumed,
            "usage_pct": round(self.total_consumed / self.monthly_budget * 100, 2),
            "allocations": len(self.allocations),
        }
