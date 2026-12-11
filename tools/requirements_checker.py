import json
import os
import re
import time
from pathlib import Path

import requests
from jsonschema import validate


REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

REQUIREMENTS_FILE = Path(
    "requirements/aeb_requirements.md"
)

PROMPT_FILE = Path(
    "prompts/requirements_review.txt"
)

API_URL = (
    "https://api.openai.com/v1/chat/completions"
)

MODEL = os.getenv(
    "OPENAI_MODEL", "gpt-4o-mini"
) or "gpt-4o-mini"


SCHEMA = {
    "type": "object",
    "required": ["findings"],
    "properties": {
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "requirement_id",
                    "severity",
                    "category",
                    "issue",
                    "recommendation"
                ],
                "properties": {
                    "requirement_id": {
                        "type": "string"
                    },
                    "severity": {
                        "enum": [
                            "HIGH",
                            "MEDIUM",
                            "LOW"
                        ]
                    },
                    "category": {
                        "type": "string"
                    },
                    "issue": {
                        "type": "string"
                    },
                    "recommendation": {
                        "type": "string"
                    }
                }
            }
        }
    }
}


def extract_requirements(document):
    pattern = (
        r"^### ([A-Z]+-AEB-\d+)\s*\n"
        r"(.*?)(?=^#{1,3} |\Z)"
    )

    return re.findall(
        pattern,
        document,
        flags=re.MULTILINE | re.DOTALL
    )


def local_review(document):
    findings = []

    ambiguous_words = [
        "quickly",
        "reliably",
        "dangerous",
        "appropriate",
        "efficiently"
    ]

    for req_id, content in extract_requirements(
        document
    ):
        matched = [
            word for word in ambiguous_words
            if re.search(
                rf"\b{word}\b",
                content,
                re.IGNORECASE
            )
        ]

        if matched:
            findings.append({
                "requirement_id": req_id,
                "severity": "HIGH",
                "category": "Ambiguity",
                "issue": (
                    "Undefined terms: "
                    + ", ".join(matched)
                ),
                "recommendation": (
                    "Replace subjective terms with "
                    "measurable acceptance criteria. "
                    "Confirm missing values with the "
                    "system engineer."
                )
            })

    return {"findings": findings}


def call_llm(document, prompt, api_key):

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": document
            }
        ],
        "response_format": {
            "type": "json_object"
        },
        "temperature": 0.2,
        "max_completion_tokens": 3000
    }

    for attempt in range(3):

        try:
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code in (
                429, 500, 502, 503, 504
            ):
                if attempt < 2:
                    time.sleep(2 ** attempt)
                    continue

            response.raise_for_status()

            result = response.json()

            content = result["choices"][0][
                "message"
            ]["content"]

            parsed = json.loads(content)

            validate(
                instance=parsed,
                schema=SCHEMA
            )

            return parsed

        except (
            requests.Timeout,
            requests.ConnectionError
        ):
            if attempt == 2:
                raise

            time.sleep(2 ** attempt)

    raise RuntimeError("LLM request failed")


def main():

    document = REQUIREMENTS_FILE.read_text(
        encoding="utf-8"
    )

    prompt = PROMPT_FILE.read_text(
        encoding="utf-8"
    )

    api_key = os.getenv("OPENAI_API_KEY")

    start_time = time.perf_counter()

    if api_key:
        try:
            result = call_llm(
                document,
                prompt,
                api_key
            )

            mode = "LIVE_LLM"
            reason = "API request successful"

        except Exception as error:

            print(
                "LLM unavailable:",
                type(error).__name__
            )

            result = local_review(document)
            mode = "RULE_BASED_FALLBACK"

            reason = (
                "API review unsuccessful: "
                + type(error).__name__
            )

    else:
        result = local_review(document)
        mode = "RULE_BASED_FALLBACK"
        reason = "API key not configured"

    validate(
        instance=result,
        schema=SCHEMA
    )

    report = {
        "mode": mode,
        "model": (
            MODEL if mode == "LIVE_LLM"
            else None
        ),
        "reason": reason,
        "requirements_reviewed": len(
            extract_requirements(document)
        ),
        "elapsed_seconds": round(
            time.perf_counter() - start_time,
            2
        ),
        "findings": result["findings"]
    }

    output = REPORT_DIR / "ai_review.json"

    output.write_text(
        json.dumps(report, indent=2),
        encoding="utf-8"
    )

    print("Review mode:", mode)

    print(
        "Requirements reviewed:",
        report["requirements_reviewed"]
    )

    print(
        "Findings:",
        len(report["findings"])
    )

    print("Report saved to:", output)


if __name__ == "__main__":
    main()
