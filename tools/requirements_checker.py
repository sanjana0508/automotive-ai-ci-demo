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

API_URL = "https://api.anthropic.com/v1/messages"

MODEL = (
    os.getenv("ANTHROPIC_MODEL")
    or "claude-haiku-4-5"
)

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
                    "Confirm missing values with "
                    "the system engineer."
                )
            })

    return {"findings": findings}


def parse_claude_response(response_data):

    text = "".join(
        block.get("text", "")
        for block in response_data["content"]
        if block.get("type") == "text"
    ).strip()

    # Remove Markdown fences if present.
    text = re.sub(
        r"^```(?:json)?\s*",
        "",
        text
    )

    text = re.sub(
        r"\s*```$",
        "",
        text
    )

    parsed = json.loads(text)

    validate(
        instance=parsed,
        schema=SCHEMA
    )

    return parsed


def call_llm(document, prompt, api_key):

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2026-10-21",
        "Content-Type": "application/json"
    }

    workspace_id = os.getenv(
        "ANTHROPIC_WORKSPACE_ID"
    )

    if workspace_id:
        headers["anthropic-workspace-id"] = (
            workspace_id
        )

    payload = {
        "model": MODEL,
        "max_tokens": 4096,
        "system": prompt,
        "messages": [
            {
                "role": "user",
                "content": document
            }
        ]
    }

    for attempt in range(3):

        try:

            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=90
            )

            print(
                "Claude HTTP status:",
                response.status_code
            )

            if not response.ok:

                try:
                    api_error = (
                        response.json()
                        .get("error", {})
                    )

                    print(
                        "API error type:",
                        api_error.get("type")
                    )

                except ValueError:
                    print(
                        "Non-JSON API error response"
                    )

            if response.status_code in (
                429, 500, 502, 503, 504, 529
            ):

                if attempt < 2:

                    delay = 2 ** attempt

                    print(
                        "Retrying in",
                        delay,
                        "seconds"
                    )

                    time.sleep(delay)
                    continue

            response.raise_for_status()

            response_data = response.json()

            if response_data.get(
                "stop_reason"
            ) == "max_tokens":

                raise ValueError(
                    "Claude response was truncated"
                )

            parsed = parse_claude_response(
                response_data
            )

            # Check that findings reference
            # requirements that actually exist.
            known_ids = {
                req_id
                for req_id, _ in
                extract_requirements(document)
            }

            for finding in parsed["findings"]:

                if finding["requirement_id"] not in known_ids:

                    raise ValueError(
                        "Unknown requirement ID "
                        "in Claude response"
                    )

            usage = response_data.get(
                "usage", {}
            )

            print(
                "Input tokens:",
                usage.get("input_tokens", 0)
            )

            print(
                "Output tokens:",
                usage.get("output_tokens", 0)
            )

            return parsed

        except (
            requests.Timeout,
            requests.ConnectionError
        ):

            if attempt == 2:
                raise

            time.sleep(2 ** attempt)

    raise RuntimeError(
        "Claude API request failed"
    )


def main():

    document = REQUIREMENTS_FILE.read_text(
        encoding="utf-8"
    )

    prompt = PROMPT_FILE.read_text(
        encoding="utf-8"
    )

    api_key = os.getenv("ANTHROPIC_API_KEY")

    start_time = time.perf_counter()

    if api_key:

        try:

            result = call_llm(
                document,
                prompt,
                api_key
            )

            mode = "LIVE_LLM"

            reason = (
                "Claude API request successful"
            )

        except Exception as error:

            print(
                "Claude unavailable:",
                type(error).__name__
            )

            result = local_review(document)

            mode = "RULE_BASED_FALLBACK"

            reason = (
                "Claude API review unsuccessful: "
                + type(error).__name__
            )

    else:

        result = local_review(document)

        mode = "RULE_BASED_FALLBACK"

        reason = (
            "ANTHROPIC_API_KEY not configured"
        )

    validate(
        instance=result,
        schema=SCHEMA
    )

    report = {
        "provider": "Anthropic",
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
