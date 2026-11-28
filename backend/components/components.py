from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Status(str, Enum):
    """Hidden or ground truth role of a character in the game."""
    CRIMINAL = "CRIMINAL"
    INNOCENT = "INNOCENT"


class Classification(str, Enum):
    """
    Status determination result computed by the Logic Agent / DPLL solver.
    - CRIMINAL: Entailed to be a criminal (KB & ~C_i is UNSAT).
    - INNOCENT: Entailed to be innocent (KB & C_i is UNSAT).
    - UNKNOWN: Neither verdict is entailed (both branches are SAT).
    - INCONSISTENT: The knowledge base itself contains a contradiction (KB is UNSAT).
    """
    CRIMINAL = "CRIMINAL"
    INNOCENT = "INNOCENT"
    UNKNOWN = "UNKNOWN"
    INCONSISTENT = "INCONSISTENT"


class VerdictResult(str, Enum):
    """
    Result returned by the Game Engine when a player submits a verdict.
    - ACCEPTED: The verdict is logically provable and correct; the card is flipped.
    - NOT_PROVABLE: The verdict cannot be deduced from current public knowledge (no guessing allowed).
    - CONTRADICTED: The verdict directly contradicts a logically forced status.
    - ALREADY_SOLVED: The target cell has already been revealed in a previous step.
    """
    ACCEPTED = "ACCEPTED"
    NOT_PROVABLE = "NOT_PROVABLE"
    CONTRADICTED = "CONTRADICTED"
    ALREADY_SOLVED = "ALREADY_SOLVED"


class ClueValidationError(ValueError):
    """Raised when a clue's parameters or referenced region are invalid (Section 4.2)."""


class StopReason(str, Enum):
    """
    Why the Logic Agent stopped its deduction loop (Section 4.4).
    - SOLVED: every cell has been revealed.
    - STUCK: KB is consistent but no hidden cell is forced (remaining cells are UNKNOWN).
    - CONTRADICTION: KB is UNSAT, or the engine rejected a verdict the agent proved.
    """
    SOLVED = "SOLVED"
    STUCK = "STUCK"
    CONTRADICTION = "CONTRADICTION"


class ClueType(str, Enum):
    """Type of clue"""
    FACT = "FACT"
    SAME = "SAME"
    DIFFERENT = "DIFFERENT"
    EXACTLY = "EXACTLY"
    AT_LEAST = "AT_LEAST"
    AT_MOST = "AT_MOST"
    IMPLIES = "IMPLIES"      # Extension 1: If A is Criminal then B is Criminal (C_a -> C_b)
    MAJORITY = "MAJORITY"    # Extension 2: Majority of cells in region are Criminal
    PARITY = "PARITY"        # Extension 3: odd / even number of people with `status` in the region
    COMPARE = "COMPARE"      # Extension 4: X has more / fewer / equally many `status` neighbors than Y
    CONNECTED = "CONNECTED"  # Extension 5: people with `status` in an ordered line form one contiguous run
    COMPOUND = "COMPOUND"    # Extension 6: conjunction of sub-clues (params["parts"])
    COUNT_WHERE = "COUNT_WHERE"  # Extension 8: exactly m of the member groups (params["members"]) have exactly k `status` people
    FLAVOR = "FLAVOR"        # Extension 7: pure flavor text, carries no logical information

@dataclass
class Clue:
    """
    Represents a logical statement/constraint attached to a cell.

    Attributes:
        id: Unique identifier for the clue (e.g., 'C_A1').
        clue_type: Type of the constraint (e.g., 'FACT', 'SAME', 'DIFFERENT', 'EXACTLY', 'AT_LEAST', 'AT_MOST').
        description: Human-readable description of the clue.
        params: Additional parameters required by the template (e.g., {'k': 2}, {'status': 'CRIMINAL'}).
        region_spec: Specification of the affected region, e.g., ('row', 1), ('col', 'A'), ('neighbors', 'A1'), ('cells', [...]).
        referenced_cells: List of cell coordinates referenced by this clue (used for CNF encoding and UI highlighting).
    """
    id: str
    clue_type: ClueType
    description: str
    params: dict = field(default_factory=dict)
    region_spec: Optional[tuple] = None
    referenced_cells: list[str] = field(default_factory=list)

    def __init__(self, id: str,
                 clue_type: ClueType,
                 description: str,
                 params: dict,
                 region_spec: Optional[tuple],
                 referenced_cells: list[str] ):
        self.id = id
        self.clue_type = clue_type
        self.description = description
        self.params = params
        self.region_spec = region_spec
        self.referenced_cells = referenced_cells



@dataclass
class Character:
    """
    Represents a character persona located at a grid cell.

    Attributes:
        name: Name of the character (e.g., 'Alice').
        profession: Occupation or role description (e.g., 'Guard', 'Detective').
    """
    name: str
    profession: str

    def __init__(self, name: str, profession: str):
        self.name = name
        self.profession = profession


    def get_name(self) -> str:
        """Getter for name"""
        return self.name


    def get_profession(self) -> str:
        """Getter for profession"""
        return self.profession



@dataclass
class Cell:
    """
    Represents a single slot on the N x N grid.

    Attributes:
        coord: Board coordinate of the cell (e.g., 'A1', 'C2').
        character: Character persona assigned to this cell.
        hidden_status: True underlying role of the character (held secretly by GameEngine).
        clue: Clue card attached to this cell.
        is_revealed: Whether this card is face-up (publicly known) or face-down.
        proved_status: Publicly verified status once proved and revealed. None while face-down.
    """
    coord: str
    character: Character
    hidden_status: Status
    clue: Clue
    is_revealed: bool = False
    proved_status: Optional[Status] = None
    def __init__(self,
                 coord: str,
                 character: Character,
                 hidden_status: Status,
                 clue: Clue,
                 is_revealed: bool,
                 proved_status: Optional[Status] = None):
        self.coord = coord
        self.character = character
        self.hidden_status = hidden_status
        self.clue = clue
        self.is_revealed = is_revealed
        self.proved_status = proved_status


    def get_name(self) -> str:
        """Getter for profession"""
        return self.character.get_name()

    def get_profession(self) -> str:
        """Getter for profession"""
        return self.character.get_profession()
