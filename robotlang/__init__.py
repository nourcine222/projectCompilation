"""RobotLang: a tiny DSL for controlling a virtual robot."""

from .ast_printer import dump_ast
from .compiler import Compiler
from .interpreter import Interpreter
from .parser import Parser
from .tokenizer import Lexer
from .vm import VM

# Re-export the most commonly used entry points for convenience.
__all__ = ["Interpreter", "Parser", "Lexer", "Compiler", "VM", "dump_ast"]
