from typing import Any

class InvalidInputError(Exception):
    def __init__(self,field:str,message:str,received:Any):
        self.field = field
        self.message = message
        self.received = received








