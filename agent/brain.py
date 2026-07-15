from ollama import chat
from enum import Enum
from dataclasses import dataclass
import json

#Response Datatypes
class BrainResponseType(Enum):
    FINAL = "final"
    TOOL = "tool"
    ERROR = "error"


@dataclass
class BrainResponse:
    type: BrainResponseType
    message: str | None = None
    tool: str |None = None
    parameters: dict | None = None



class Brain:
    def __init__(self):
        self.model = "qwen2.5:7b"
        print("Creating Brain, Model is " + self.model + "\n")

    def think(self, messages):
        print("What agent is being told")
        print(json.dumps(messages, indent=2))
        print("Thinking...\n")
        response = chat(
            model=self.model,
            messages=messages
        )
        content = response["message"]["content"]
        print("========== RAW RESPONSE ==========")
        print(content)
        
        print("==================================")
        try:
            data = json.loads(content)

            return {"mainResponse" : BrainResponse(
            type=BrainResponseType(data["type"]),
            message=data.get("message"),
            tool=data.get("tool"),
            parameters=data.get("parameters")
        ), "error": None}
        except json.decoder.JSONDecodeError as e:
            print("Json Decoder Error")
            return {"mainResponse" : BrainResponse(
            type=BrainResponseType.ERROR,
            message="Brain returned invalid JSON."
        ), "error" : e}
        

        '''
        return {"mainResponse" : BrainResponse(
            type=BrainResponseType(data["type"]),
            message=data.get("message"),
            tool=data.get("tool"),
            parameters=data.get("parameters")
        ), "error": None}
        '''