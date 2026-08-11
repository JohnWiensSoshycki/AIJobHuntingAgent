from ollama import chat
from enum import Enum
from dataclasses import dataclass
import json
import string



def summarize(message: string ):
    response = chat(
            model="qwen2.5:3b",
            messages=message,
            keep_alive="1m"
        )
    