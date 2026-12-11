import html
import json
import os
import xml.etree.ElementTree as ET
from pathlib import Path


REPORT_DIR = Path("reports")


def read_test_results():

    xml_file = REPORT_DIR / "test_results.xml"

    if not xml_file.exists():
        return None

    root = ET.parse(xml_file).getroot()

    tests = int(root.get("tests", 0))
    failures = int(root.get("failures", 0))
    errors = int(root.get("errors", 0))

    skipped = len(
        root.findall(".//testcase/skipped")
    )

    passed = (
        tests - failures - errors - skipped
    )

    return {
        "total": tests,
        "passed": passed,
        "failed": failures + errors,
        "skipped": skipped,
        "duration": root.get("time", "0")
    }


def read_ai_results():

    path = REPORT_DIR / "ai_review.json"

    if not path.exists():
        return None

    return json.loads(
        path.read_text(encoding="utf-8")
    )


def safe_text(value):

    return html.escape(
        str(value)
    ).replace("|", "&#124;").replace(
        "\n", " "
    ).replace("@", "&#64;")


def main():

    repository = os.environ["GITHUB_REPOSITORY"]
    run_id = os.environ["GITHUB_RUN_ID"]

    commit = os.getenv("SOURCE_SHA", "unknown")

    image_base = os.getenv(
        "IMAGE_BASE_URL", ""
    )

    build_status = os.getenv(
        "BUILD_STATUS", "unknown"
    )

    test_status = os.getenv(
        "TEST_STATUS", "unknown"
    )

    run_url = (
        f"https://github.com/{repository}"
        f"/actions/runs/{run_id}"
    )

    lines = [
        "<!-- automotive-ci-report -->",
        "# Automotive Software CI Report",
        "",
        "Educational AEB simulation.",
        "",
        f"Source commit: `{commit}`",
        "",
        f"[View workflow execution]({run_url})",
        "",
        "## Pipeline Status",
        "",
        "| Stage | Result |",
        "|---|---|",
        f"| C++ Build | {build_status} |",
        f"| GoogleTest | {test_status} |",
        ""
    ]

    tests = read_test_results()

    lines.extend([
        "## GoogleTest Results",
        ""
    ])

    if tests:
        lines.extend([
            "| Metric | Result |",
            "|---|---:|",
            f"| Total | {tests['total']} |",
            f"| Passed | {tests['passed']} |",
            f"| Failed | {tests['failed']} |",
            f"| Skipped | {tests['skipped']} |",
            (
                "| Execution time | "
                f"{tests['duration']} s |"
            ),
            ""
        ])
    else:
        lines.append(
            "Test results unavailable."
        )

    lines.extend([
        "",
        "## Nominal Unit Test Plots",
        ""
    ])

    for filename, title in [
        (
            "ttc_response.png",
            "Expected vs Actual TTC"
        ),
        (
            "brake_response.png",
            "Expected vs Actual Brake Request"
        )
    ]:
        plot = REPORT_DIR / "plots" / filename

        if plot.exists() and image_base:
            lines.extend([
                f"### {title}",
                "",
                f"![{title}]({image_base}/{filename})",
                ""
            ])

    if not image_base:
        lines.append(
            "Download available plots from "
            "the workflow artifacts."
        )

    lines.extend([
        "",
        "## Requirements Review",
        ""
    ])

    ai = read_ai_results()

    if ai:

        lines.extend([
            f"**Mode:** {safe_text(ai['mode'])}",
            "",
            f"**Model:** {safe_text(ai['model'])}",
            "",
            f"**Status:** {safe_text(ai['reason'])}",
            "",
            (
                "**Requirements reviewed:** "
                f"{ai['requirements_reviewed']}"
            ),
            "",
            (
                "**Review duration:** "
                f"{ai['elapsed_seconds']} seconds"
            ),
            "",
            (
                "**Findings:** "
                f"{len(ai['findings'])}"
            ),
            "",
            "| Requirement | Severity | Category |",
            "|---|---|---|"
        ])

        for finding in ai["findings"]:
            lines.append(
                "| "
                + safe_text(
                    finding["requirement_id"]
                )
                + " | "
                + safe_text(finding["severity"])
                + " | "
                + safe_text(finding["category"])
                + " |"
            )

        for finding in ai["findings"]:
            lines.extend([
                "",
                "### " + safe_text(
                    finding["requirement_id"]
                ),
                "",
                "**Issue:** " + safe_text(
                    finding["issue"]
                ),
                "",
                "**Recommendation:** " + safe_text(
                    finding["recommendation"]
                )
            ])

    else:
        lines.append(
            "Requirements review unavailable."
        )

    lines.extend([
        "",
        "---",
        "Requirements findings are advisory.",
        "Build and unit tests are mandatory gates.",
        "Human engineering review remains required."
    ])

    output = REPORT_DIR / "pr_report.md"

    output.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("PR report generated:", output)


if __name__ == "__main__":
    main()
