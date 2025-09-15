from typing import List

from pydantic import BaseModel, Field


class Source(BaseModel):
    url: str = Field(description="The URL of the source")


class AgentResponce(BaseModel):
    answer: str = Field(description="The agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to create the answer"
    )
