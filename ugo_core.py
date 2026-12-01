# SPDX-License-Identifier: Apache-2.0
"""Demonstration of bounded action execution. No operating-system access."""
from dataclasses import dataclass
from enum import Enum

class Action(Enum):
    READ = "read"
    SET = "set"

@dataclass(frozen=True)
class Plan:
    action: Action
    key: str
    value: str = ""

@dataclass(frozen=True)
class Result:
    status: str
    value: str = ""

class MemoryAdapter:
    def __init__(self):
        self.values = {}
    def read(self, key):
        return self.values.get(key, "")
    def write(self, key, value):
        self.values[key] = value

class Engine:
    def __init__(self, adapter):
        self.adapter = adapter
    def execute(self, plan, *, approved=False):
        if not isinstance(plan, Plan) or not isinstance(plan.action, Action):
            return Result("denied")
        if not isinstance(plan.key, str) or not plan.key or len(plan.key) > 128 or not isinstance(plan.value, str) or len(plan.value) > 4096:
            return Result("denied")
        if plan.action is Action.SET and approved is not True:
            return Result("denied")
        try:
            if plan.action is Action.READ:
                return Result("success", self.adapter.read(plan.key))
            self.adapter.write(plan.key, plan.value)
            if self.adapter.read(plan.key) != plan.value:
                return Result("verification_failed")
            return Result("success", plan.value)
        except Exception:
            return Result("adapter_error")
