# Automotive AI-Assisted CI/CD Pipeline

An end-to-end automotive software engineering proof of concept
demonstrating AI-assisted requirements analysis, automated C++
unit testing, numerical test visualization, and pull request
reporting.

## Quick Links

- [Source Code](https://github.com/sanjana0508/automotive-ai-ci-demo/tree/feature/aeb-ci-demo)
- [Pull Request Demonstration](https://github.com/sanjana0508/automotive-ai-ci-demo/pull/1)
- [CI/CD Execution History](https://github.com/sanjana0508/automotive-ai-ci-demo/actions)

## 1. Project Objective

This project demonstrates how AI-assisted requirements
engineering and automated software verification can be
integrated into an automotive development workflow.

The primary objectives are:

- Identify ambiguous, incomplete, and untestable requirements
  early in the development lifecycle.
- Automatically compile and verify embedded C++ software.
- Generate numerical plots from actual unit test execution.
- Provide actionable engineering feedback directly within
  pull requests.
- Maintain deterministic quality gates independently of AI
  availability.

## 2. Demonstration Results

The following results were recorded during successful
workflow execution #4.

| Metric | Observed Result |
|---|---|
| CI/CD execution | Successful |
| Total pipeline duration | 43 seconds |
| C++ build | Passed |
| GoogleTest results | 11/11 passed |
| Failed tests | 0 |
| Skipped tests | 0 |
| Requirements reviewed | 10 |
| AI-generated findings | 13 |
| High severity findings | 5 |
| Medium severity findings | 6 |
| Low severity findings | 2 |
| AI review duration | 14.03 seconds |
| AI provider | Anthropic |
| AI model | Claude Haiku 4.5 |
| Execution mode | LIVE_LLM |
| Embedded PR plots | 2 |

AI findings represent potential requirements-quality issues
and require human engineering review.

## 3. System Architecture

```mermaid
flowchart TD
    A[Developer Pull Request] --> B[GitHub Actions]

    B --> C[CMake Configuration]
    C --> D[C++ Compilation]
    D --> E[GoogleTest Execution]
    E --> F[XML Test Results]
    E --> G[CSV Numerical Data]
    G --> H[Python Matplotlib]
    H --> I[PNG Test Plots]

    B --> J[Automotive Requirements]
    J --> K[Python Requirements Checker]
    L[Review Prompt] --> K
    K --> M[Claude REST API]
    M --> N{Response Valid?}
    N -->|Yes| O[Validated AI Findings]
    N -->|No| P[Rule-Based Fallback]
    K -->|API unavailable| P

    F --> Q[PR Report Generator]
    I --> Q
    O --> Q
    P --> Q

    Q --> R[Automated PR Comment]
    Q --> S[Workflow Artifacts]
    Q --> T[Actions Summary]

    D --> U[Mandatory Quality Gates]
    E --> U
    I --> U
```

## 4. Automotive Use Case

Automatic Emergency Braking (AEB) is used as the
demonstration scenario.

The simplified software controller evaluates object distance,
closing velocity, and Time to Collision (TTC) to determine
whether a simulated braking request should be generated.

TTC = Object Distance / Closing Velocity

The demonstration uses a two-second TTC threshold.

This threshold is for educational simulation only and is
not a validated production vehicle calibration.

## 5. Requirements Engineering

Requirements are decomposed across multiple levels:

| Level | Responsibility |
|---|---|
| Vehicle | Overall emergency braking behavior |
| System | Collision-risk evaluation and braking behavior |
| Component | Controller responsibilities and interfaces |
| Software | Implementable and testable software behavior |

Each requirement has a unique identifier to support
traceability and structured review.

The requirements are maintained in:

[Automotive Requirements](requirements/aeb_requirements.md)

The project incorporates requirements-engineering principles
associated with Automotive SPICE, including clarity,
testability, consistency, and traceability.

It does not claim formal Automotive SPICE compliance.

## 6. AI Requirements Checker

The requirements checker integrates the Anthropic Claude
Messages API using Python.

### Review Criteria

- Clarity and ambiguity
- Completeness
- Atomicity
- Measurability
- Testability
- Parent requirement traceability
- Interface definitions
- Timing constraints
- Fault handling
- Cross-requirement consistency

### Processing Flow

1. Read the requirements document.
2. Load the configurable review prompt.
3. Submit the requirements to the Claude API.
4. Parse the structured JSON response.
5. Validate the response against a JSON Schema.
6. Verify that reported requirement IDs exist.
7. Generate a machine-readable review report.
8. Publish findings directly within the pull request.

### Reliability Features

- API request timeout
- Retry handling for transient failures
- Exponential backoff
- JSON Schema validation
- Requirement ID validation
- Configurable model selection
- Token usage logging
- Rule-based fallback

AI findings remain advisory. Human engineering review
is required before accepting recommendations.

## 7. Rule-Based vs. AI-Assisted Review

Two execution modes are supported.

| Metric | Rule-Based Fallback | Live Claude |
|---|---|---|
| Review approach | Keyword matching | Semantic analysis |
| Requirements reviewed | 10 | 10 |
| Observed findings | 1 | 13 |
| Observed review duration | 0.32 s | 14.03 s |

The rule-based checker detects predefined ambiguous terms.

The LLM can additionally evaluate semantic relationships,
missing acceptance criteria, interface definitions,
testability, and consistency between requirements.

The difference in finding counts does not establish
comparative accuracy. A labeled evaluation dataset and
human verification would be needed to measure precision,
recall, and false-positive rates.

## 8. Example AI Finding

Requirement: SW-AEB-006

Severity: HIGH

Category: Clarity and Ambiguity

Issue:

The term "quickly" is undefined and does not specify
a measurable response-time threshold.

Recommended improvement:

Replace subjective terminology with measurable acceptance
criteria. Confirm timing limits and operating conditions
with the responsible system engineer.

This demonstrates how AI can identify requirements that
are difficult to implement or verify objectively.

## 9. C++ Software Verification

The demonstration uses C++17, CMake, and GoogleTest.

Unit tests cover nominal behavior, boundary conditions,
invalid inputs, and controller edge cases.

GoogleTest generates:

- XML test execution results
- CSV numerical test data from the nominal scenario

The expected values are defined in the test scenario,
while actual values are obtained by executing the
controller implementation.

## 10. Automated Unit Test Visualization

Python and Matplotlib generate plots from the CSV data
produced during actual unit test execution.

### Expected vs. Actual Time to Collision

![TTC Response](docs/evidence/ttc_response.png)

### Expected vs. Actual Braking Request

![Brake Response](docs/evidence/brake_response.png)

The nominal test demonstrates agreement between expected
and actual controller behavior for the tested scenario.

The plots are automatically published inside the pull
request using GitHub-hosted image URLs.

[View Automated Pull Request Report](https://github.com/sanjana0508/automotive-ai-ci-demo/pull/1)

## 11. CI/CD Pipeline

The GitHub Actions workflow automatically executes when
a pull request is opened, reopened, or updated.

The workflow performs:

1. Source code checkout
2. Python environment setup
3. Dependency installation
4. CMake configuration
5. C++ compilation
6. GoogleTest execution
7. Numerical plot generation
8. AI requirements review
9. Plot publication
10. PR report generation
11. Artifact upload
12. Automated PR commenting
13. Mandatory quality-gate enforcement

Compilation, unit tests, and plot generation/publication
are mandatory checks in this demonstration.

AI findings are advisory and do not independently block
the pipeline.

## 12. Repository Structure

| Path | Purpose |
|---|---|
| include/ | C++ controller interface |
| src/ | Controller implementation |
| tests/ | GoogleTest verification |
| requirements/ | Hierarchical automotive requirements |
| prompts/ | Configurable LLM review instructions |
| tools/ | Python review, plotting, and reporting utilities |
| .github/workflows/ | CI/CD workflow configuration |
| docs/evidence/ | Preserved demonstration results |
| CMakeLists.txt | C++ build configuration |
| requirements.txt | Python dependencies |

## 13. Technology Stack

- C++17
- CMake
- GoogleTest
- Python 3.11
- Matplotlib
- Anthropic Claude API
- REST API and JSON
- JSON Schema
- GitHub Actions
- Markdown and Mermaid

## 14. Running the Demonstration

1. Create a feature branch.
2. Modify requirements, implementation, or tests.
3. Open a pull request targeting main.
4. Allow GitHub Actions to execute automatically.
5. Review the automated pull request comment.
6. Inspect the workflow logs and generated artifacts.

For live AI execution, configure the repository Actions
secret ANTHROPIC_API_KEY.

The model can optionally be configured using the
ANTHROPIC_MODEL repository variable.

If API access is unavailable, the requirements checker
uses a clearly labeled rule-based fallback.

## 15. Security and Engineering Considerations

- API credentials are stored in GitHub Actions secrets.
- Credentials are not committed to source control.
- Only synthetic requirements and demonstration code
  are submitted to the LLM.
- AI-generated responses are validated before reporting.
- AI findings remain separate from deterministic
  software quality gates.
- The workflow is intended for trusted same-repository
  branches in a personal demonstration environment.

A production deployment would require stronger permission
isolation, approved AI endpoints, data-governance controls,
and enterprise-approved artifact hosting.

## 16. Future Enhancements

- Docker-based reproducible execution environments
- Shared CI/CD workflows across multiple repositories
- Repository-specific configuration files
- Requirements-to-test traceability automation
- AI evaluation datasets and prompt regression tests
- Incremental review of changed requirements
- Automated updates to a single PR report comment
- Typst-based engineering documentation generation

## 17. Scope and Limitations

This project is an educational automotive software
engineering proof of concept.

It is not a production-certified AEB controller,
functional safety implementation, or formal Automotive
SPICE assessment tool.

The numerical results represent a simplified unit test
scenario rather than physical vehicle validation.

## Author

Sanjana Vanka Sridhar
