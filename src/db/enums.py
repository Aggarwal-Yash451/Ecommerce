from enum import Enum

class Status(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"