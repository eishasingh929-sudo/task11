# Boundary: Enforcement
"""Enforcement Engine boundary (authority only)."""

from typing import Protocol, Optional
from uniguru.core.core import (
    UniGuruCoreRequest,
    UniGuruCoreResponse,
    PolicyDecision,
)

class EnforcementInterface(Protocol):
    def check(
        self,
        request: UniGuruCoreRequest,
        candidate: UniGuruCoreResponse
    ) -> PolicyDecision:
        ...

class UniGuruEnforcement:
    """
    Real Enforcement Engine.
    Final authority on all responses.
    """
    def check(
        self,
        request: UniGuruCoreRequest,
        candidate: UniGuruCoreResponse
    ) -> PolicyDecision:
        # Final audit of candidate policy
        if candidate.policy and candidate.policy.verdict == "block":
            return PolicyDecision(verdict="block", reason=f"Enforcement confirming block: {candidate.policy.reason}")
        
        # Additional enforcement rules could go here
        return PolicyDecision(verdict="allow", reason="Enforcement approved")
