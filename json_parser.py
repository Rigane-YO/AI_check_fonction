
import json
from enum import Enum
from typing import Any


class JSONState(Enum):
    """Represent the parsing status of a JSON document."""

    START = "start"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    ERROR = "error"


class JSONParser:
    """Incrementally inspect and validate a JSON document."""

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        """Reset the parser to its initial state."""

        self.state = JSONState.START
        self.buffer = ""
        self.stack: list[str] = []
        self.in_string = False
        self.escape_next = False

    def advance(self, text: str) -> None:
        """Consume text and update the JSON parsing state."""

        if self.state in (JSONState.DONE, JSONState.ERROR):
            raise ValueError("The parser must be reset before continuing.")

        for char in text:
            self.buffer += char

            if self.in_string:
                if self.escape_next:
                    self.escape_next = False
                elif char == "\\":
                    self.escape_next = True
                elif char == '"':
                    self.in_string = False

                continue

            if char.isspace():
                continue

            if self.state == JSONState.START:
                if char != "{":
                    self.state = JSONState.ERROR
                    raise ValueError("The JSON document must start with '{'.")

                self.state = JSONState.IN_PROGRESS
                self.stack.append("{")
                continue

            if char == '"':
                self.in_string = True

            elif char in "{[":
                self.stack.append(char)

            elif char in "}]":
                if not self.stack:
                    self.state = JSONState.ERROR
                    raise ValueError("Unexpected closing bracket.")

                expected = "{" if char == "}" else "["

                if self.stack[-1] != expected:
                    self.state = JSONState.ERROR
                    raise ValueError("Mismatched JSON brackets.")

                self.stack.pop()

                if not self.stack:
                    self.state = JSONState.DONE

    def is_complete(self) -> bool:
        """Check whether the JSON document is structurally complete."""

        return (
            self.state == JSONState.DONE
            and not self.in_string
            and not self.stack
        )

    def get_result(self) -> dict[str, Any]:
        """Decode and return the completed JSON object."""

        if not self.is_complete():
            raise ValueError("The JSON document is incomplete.")

        try:
            result = json.loads(self.buffer)
        except json.JSONDecodeError as error:
            raise ValueError(f"Invalid JSON: {error}") from error

        if not isinstance(result, dict):
            raise ValueError("The JSON result must be an object.")

        return result
