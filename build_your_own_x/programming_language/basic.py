###########################################################
#########################  Tokens  ########################
###########################################################

from enum import StrEnum, auto


class TokenType(StrEnum):
    INTEGER = auto() # "integer"
    FLOAT = auto() # "float"
    PLUS = auto() # "plus"
    MINUS = auto() # "minus"
    MUL = auto() # "mul"
    DIV = auto() # "div"
    LPAREN = auto() # "lparen"
    RPAREN = auto() # "rparen"


class Token:
    def __init__(self, _type, value):
        self.type = _type
        self.value = value

    def __repr__(self):
        if self.value: return f"{self.type}:{self.value}"
        return f"{self.type}"


# Works seamlessly as a string
assert OrderStatus.PENDING == "pending"