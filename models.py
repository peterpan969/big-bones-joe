from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    status: str = "nieuw"
    created_at: datetime = field(default_factory=datetime.now)
    finished_at: Optional[datetime] = None


@dataclass
class Project:
    id: int
    name: str
    is_closed: bool = False
    tasks: List[Task] = field(default_factory=list)
