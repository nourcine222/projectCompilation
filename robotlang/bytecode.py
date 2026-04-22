"""Bytecode containers used by the compiler and virtual machine."""

from __future__ import annotations

from dataclasses import dataclass, field

from .ast_nodes import Position


@dataclass(frozen=True)
class Instruction:
    """A single low-level operation emitted by the compiler."""

    op: str
    args: tuple[object, ...] = ()
    pos: Position | None = None


@dataclass
class FunctionCode:
    """Compiled instruction stream for a procedure body."""

    name: str
    params: list[str]
    instructions: list[Instruction] = field(default_factory=list)


@dataclass
class BytecodeProgram:
    """Compiled instruction stream for a full program."""

    instructions: list[Instruction] = field(default_factory=list)
