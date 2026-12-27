import math
import sys
from pathlib import Path

import anthropic
from pydantic import BaseModel, Field, ValidationError

MODEL = "claude-sonnet-5-5"
QUESTION = "Some people think children should start school early. Do you agree?"


class Criterion(BaseModel):
    band: int = Field(ge=0, le=9)
    comment: str


class EssayGrade(BaseModel):
    task_response: Criterion
    coherence_cohesion: Criterion
    lexical_resource: Criterion
    grammar: Criterion


def overall_band(g: EssayGrade) -> float:
    bands = [g.task_response.band, g.coherence_cohesion.band,
             g.lexical_resource.band, g.grammar.band]
    return math.floor(sum(bands) / 4 * 2 + 0.5) / 2


def grade(client: anthropic.Anthropic, question: str, essay: str) -> EssayGrade | None:
    response = client.messages.parse(
        model=MODEL,
        max_tokens=4096,
        system="You are a strict IELTS Writing Task 2 examiner.",
        messages=[{
            "role": "user",
            "content": f"<question>{question}</question>\n<essay>{essay}</essay>\nGrade this essay.",
        }],
        output_format=EssayGrade,
    )
    print("stop_reason:", response.stop_reason, file=sys.stderr)
    return response.parsed_output


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python grade.py essay.txt")
    essay = Path(sys.argv[1]).read_text(encoding="utf-8")
    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY 환경 변수를 읽는다
    try:
        result = grade(client, QUESTION, essay)
    except ValidationError as e:
        sys.exit(f"Invalid or cut-off JSON: {e}")
    if result is None:
        sys.exit("No answer. Check stop_reason.")
    print("Overall:", overall_band(result), file=sys.stderr)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
