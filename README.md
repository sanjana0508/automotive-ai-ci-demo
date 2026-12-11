# Automotive AI CI Pipeline

An automotive software engineering proof of concept demonstrating AI-assisted requirements analysis, automated C++ unit verification, and pull request visualization.

## Project Objectives

- Improve automotive requirements quality.
- Automate software verification.
- Generate numerical unit test plots.
- Publish engineering feedback inside PRs.
- Demonstrate maintainable CI/CD tooling.

## Demonstration Use Case

Automatic Emergency Braking (AEB).
The simulated controller calculates Time to Collision using object distance and closing velocity and generates a simulated braking request.
This is an educational demonstration, not a production-ready automotive safety controller.

## Architecture

Pull Request
  -> GitHub Actions
  -> CMake and C++ Build
  -> GoogleTest
  -> XML and CSV Reports
  -> Python and Matplotlib
  -> LLM Requirements Review
  -> Automated Pull Request Report

## Technology Stack

- C++17
- CMake
- GoogleTest
- Python 3.11
- Matplotlib
- REST API
- Anthropic Claude API
- JSON Schema
- GitHub Actions

## Requirements Engineering

Requirements are organized into:

- Vehicle-level requirements
- System-level requirements
- Component-level requirements
- Software-level requirements

Requirement identifiers provide traceability
between requirements, implementation and tests.

## AI Requirements Checker

The checker evaluates:

- Ambiguity
- Completeness
- Atomicity
- Testability
- Measurability
- Traceability
- Interface and timing constraints
- Fault handling

Live LLM responses are validated against a JSON Schema.
If the API is unavailable, the tool uses a clearly labeled rule-based fallback.
AI findings are advisory and require human engineering review.

## Unit Verification

Google Test covers nominal behavior, boundary conditions, invalid inputs and edge cases.
The nominal scenario exports independently specified expected values and actual controller outputs to CSV.
Matplotlib generates:
- Expected versus actual TTC
- Expected versus actual braking request

## Running the Pipeline

1. Create a feature branch.
2. Modify requirements, code or tests.
3. Open a pull request targeting main.
4. GitHub Actions executes automatically.
5. Review the generated PR comment.
6. Download artifacts if needed.

## API Configuration

Configure a repository Actions secret named:
ANTHROPIC_API_KEY
Optionally configure a repository variable:
ANTHROPIC_MODEL
Never commit API credentials to source control.

## Quality Gates

C++ compilation and GoogleTest execution are mandatory checks.
Plot generation and publication are also required for this demonstration.
AI requirements findings are advisory.

## Security and Limitations

This workflow is intended for trusted branches within a personal demonstration repository.
Only synthetic requirements and original demonstration code are used.
No confidential automotive production code or proprietary requirements are included.
Public image hosting is used for PR plots.

## Future Improvements

- Docker-based reproducible execution
- Shared reusable workflows
- Repository-specific configuration
- AI evaluation datasets
- Prompt regression testing
- Requirement-to-test traceability matrix
- Typst documentation generation
- Enterprise-approved artifact hosting
