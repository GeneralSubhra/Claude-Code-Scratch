from __future__ import annotations
import abc
from pydantic import BaseModel
from enum import Enum
from typing import TypedDict, Any, List3
from dataclasses import dataclass

class ToolKind(str, Enum):
    READ="read"
    WRITE="write"
    SHELL="shell"
    NETWORK="network"
    MEMORY="memory"
    MCP="mcp"
    OTHER="other"

@dataclass
class toolResult:
    sucess:bool
    output:str
    error: str | None = None
    metadata:dict[str,Any]=field(default_factory=dict)



@dataclass
class ToolInvocation:
    params: dict[str,Any]
    cwd: Path


class ToolArgsSchema(TypedDict):
    parameters: dict[str, Any]

class Tool(abc.ABC):
    name:str = "base_tool"
    description:str = "base tool"
    kind:ToolKind=ToolKind.READ
    args_schema = {}  # python type hints

    def __init__(self)-> None:
        pass

    @property    
    def schema(self)-> dict[str,Any] | type['BaseModel']:
        raise NotImplementedError("Tool must have define schema property Oor class atrribute!!!")

    @abc.abstractclassmethod
    async def execute(self,invocation: ToolInvocation) -> toolResult:
        pass

    def validate_params(self,params:dict[str,Any])->list[str]:
        schema = self.schema
        #for pydantic
        if isinstance(schema,type) and issubclass(schema,BaseModel):
            try:
                schema(**params)
            except ValidationError as e:
                errors=[]
                for error in e.errors():
                    field=".".join(str(x) for x in error.get("loc",[]))
                    msg=error.get("msg","Validation error")
                    error.append(f"Parameter '{field}':{msg}")
                return errors
            except Exception as e:
                return [str(e)]

        return []
     
    def is_muatating(self)

    