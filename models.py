# models.py
from dataclasses import dataclass, field
import itertools

_id_iter = itertools.count()

@dataclass
class Driver:
    x: float
    y: float
    node: str
    available: bool = True
    id: int = field(default_factory=lambda: next(_id_iter))

@dataclass
class Rider:
    x: float
    y: float
    node: str
    id: int = field(default_factory=lambda: next(_id_iter))
