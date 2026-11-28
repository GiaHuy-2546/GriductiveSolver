"""Tests kiểm tra tính toàn vẹn của Game Engine (Mục 4.4). Chạy: python -m pytest tests/"""

import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.components.components import ClueValidationError, Status, StopReason
from backend.game import GameEngine, get_sample_3x3_puzzle


def test_unsat_kb_with_no_hidden_cells_is_not_solved():
    agent = GameEngine(get_sample_3x3_puzzle()).logic_agent
    # Lật hết với mọi ô là Innocent: trái với clue mở sẵn
    agent.proved_statuses = {c: Status.INNOCENT for c in agent.all_coords}
    assert agent.current_stop_reason() == StopReason.CONTRADICTION
    assert agent.run(lambda *_: None).stop_reason == StopReason.CONTRADICTION


@pytest.mark.parametrize("mutate", [
    lambda cells: cells.pop(),
    lambda cells: cells.append(copy.deepcopy(cells[0])),
    lambda cells: cells[-1].update(coord="Z9"),
], ids=["missing", "duplicated", "unknown"])
def test_incomplete_or_malformed_board_is_rejected(mutate):
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    mutate(puzzle["cells"])
    with pytest.raises(ClueValidationError, match="invalid board"):
        GameEngine(puzzle)


def test_hidden_solution_violating_a_clue_is_rejected():
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    for cell in puzzle["cells"]:
        cell["status"] = Status.INNOCENT.value
    with pytest.raises(ClueValidationError, match="false for the hidden solution"):
        GameEngine(puzzle)
