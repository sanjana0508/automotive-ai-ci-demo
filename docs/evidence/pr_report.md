<!-- automotive-ci-report -->
# Automotive Software CI Report

Educational AEB simulation.

Source commit: `2a1e111e7d2cf583b2071e96716d3c1e5986b187`

[View workflow execution](https://github.com/sanjana0508/automotive-ai-ci-demo/actions/runs/48710034111)

## Pipeline Status

| Stage | Result |
|---|---|
| C++ Build | success |
| GoogleTest | success |

## GoogleTest Results

| Metric | Result |
|---|---:|
| Total | 11 |
| Passed | 11 |
| Failed | 0 |
| Skipped | 0 |
| Execution time | 0. s |


## Nominal Unit Test Plots

### Expected vs Actual TTC

![Expected vs Actual TTC](https://raw.githubusercontent.com/sanjana0508/automotive-ai-ci-demo/b199eb46aedd1cba353c2d254e02931eca045f78/ttc_response.png)

### Expected vs Actual Brake Request

![Expected vs Actual Brake Request](https://raw.githubusercontent.com/sanjana0508/automotive-ai-ci-demo/b199eb46aedd1cba353c2d254e02931eca045f78/brake_response.png)


## Requirements Review

**Mode:** LIVE_LLM

**Model:** claude-haiku-4-5

**Status:** Claude API request successful

**Requirements reviewed:** 10

**Review duration:** 14.12 seconds

**Findings:** 14

| Requirement | Severity | Category |
|---|---|---|
| SW-AEB-006 | HIGH | Clarity and Ambiguity |
| SW-AEB-006 | HIGH | Clarity and Ambiguity |
| SW-AEB-006 | HIGH | Clarity and Ambiguity |
| SW-AEB-006 | HIGH | Testability |
| SW-AEB-006 | HIGH | Measurability |
| SW-AEB-006 | MEDIUM | Atomicity |
| SYS-AEB-002 | MEDIUM | Completeness |
| CMP-AEB-001 | MEDIUM | Interface Definitions |
| SW-AEB-001 | MEDIUM | Completeness |
| SW-AEB-002 | MEDIUM | Timing Constraints |
| SW-AEB-004 | MEDIUM | Completeness |
| SW-AEB-005 | MEDIUM | Consistency |
| SW-AEB-002 | MEDIUM | Fault Handling |
| SYS-AEB-001 | LOW | Completeness |

### SW-AEB-006

**Issue:** Term &#x27;quickly&#x27; is not quantified. No specific response time constraint is defined (e.g., milliseconds, latency budget).

**Recommendation:** Replace &#x27;quickly&#x27; with a measurable timing constraint, e.g., &#x27;The system shall generate a braking request within TBD milliseconds of TTC threshold detection.&#x27;

### SW-AEB-006

**Issue:** Term &#x27;reliably&#x27; is not defined. No reliability metric, failure rate, or availability target is specified.

**Recommendation:** Replace &#x27;reliably&#x27; with a quantified requirement, e.g., &#x27;The system shall achieve a diagnostic coverage of TBD% for sensor validity detection&#x27; or &#x27;The system shall not generate false braking requests more than TBD times per million activation cycles.&#x27;

### SW-AEB-006

**Issue:** Phrase &#x27;dangerous situation&#x27; is subjective and undefined. It is unclear what scenarios, sensor thresholds, or conditions constitute a &#x27;dangerous situation&#x27; in context of this requirement.

**Recommendation:** Define &#x27;dangerous situation&#x27; explicitly by reference to parent requirement SYS-AEB-002 and measurable conditions (e.g., &#x27;TTC ≤ 2.0 seconds with valid sensor data&#x27;), or provide a requirements cross-reference.

### SW-AEB-006

**Issue:** No acceptance criteria or test conditions are provided. It is impossible to design an objective test to verify &#x27;quickly and reliably.&#x27;

**Recommendation:** Add measurable acceptance criteria, e.g., &#x27;Response latency shall not exceed TBD ms in TBD% of test scenarios&#x27; and &#x27;False negative rate shall not exceed TBD%.&#x27;

### SW-AEB-006

**Issue:** Requirement contains two qualitative adjectives (&#x27;quickly,&#x27; &#x27;reliably&#x27;) with no numerical bounds, units, or tolerance ranges.

**Recommendation:** Define separate atomic requirements with measurable criteria: one for latency/timing and one for reliability/diagnostic coverage.

### SW-AEB-006

**Issue:** Requirement conflates two distinct concerns: response speed and reliability. These should be separated into independent requirements.

**Recommendation:** Split into two requirements: SW-AEB-006a (response timing) and SW-AEB-006b (reliability metric).

### SYS-AEB-002

**Issue:** Requirement defines threshold action (&#x27;when collision risk exceeds a defined threshold&#x27;) but does not specify the threshold value or its units.

**Recommendation:** Either specify the threshold numerically (e.g., &#x27;TTC ≤ 2.0 seconds&#x27;) or reference a child requirement (SW-AEB-002) that defines it. Document whether threshold is TTC, distance, or another metric.

### CMP-AEB-001

**Issue:** No data type, range, or precision specification for input parameters (distance, closing velocity, sensor validity).

**Recommendation:** Define input interfaces: distance range (e.g., 0–300 m, resolution TBD), closing velocity range (e.g., 0–100 m/s), and sensor validity enumeration (e.g., valid/invalid).

### SW-AEB-001

**Issue:** Requirement defines calculation (&#x27;TTC = distance / closing velocity&#x27;) but does not specify handling of edge case where closing velocity equals zero.

**Recommendation:** Reference SW-AEB-005 explicitly or add clause: &#x27;When closing velocity is ≤ 0, TTC calculation is undefined; see SW-AEB-005 for handling.&#x27;

### SW-AEB-002

**Issue:** No latency or response time constraint specified. It is undefined when the braking request must be generated relative to TTC calculation or sensor input acquisition.

**Recommendation:** Add timing constraint, e.g., &#x27;The braking request shall be generated within TBD milliseconds of TTC threshold detection.&#x27;

### SW-AEB-004

**Issue:** Requirement lists three failure conditions (invalid sensor data, negative distance, non-finite inputs) but does not specify the status output format, enumeration values, or whether multiple failures are reported simultaneously.

**Recommendation:** Define status output interface: enumeration values (e.g., INVALID_INPUT, INVALID_SENSOR, NEGATIVE_DISTANCE, etc.), and specify whether multiple failures trigger a single status or a bitmask.

### SW-AEB-005

**Issue:** SW-AEB-005 specifies &#x27;no approaching collision&#x27; and &#x27;no braking request&#x27; for non-positive closing velocity. However, the status/output behavior is not defined. It is unclear whether this condition returns a specific status code or nominal output with no request.

**Recommendation:** Clarify output behavior: does this condition return a status code (similar to SW-AEB-004), or does it return nominal TTC with braking request flag set to false?

### SW-AEB-002

**Issue:** SW-AEB-002 requires valid sensor data for braking request, but does not specify how the controller detects sensor invalidity or what output is generated when sensor data becomes invalid during operation.

**Recommendation:** Define sensor validity check logic and fallback behavior, e.g., &#x27;When sensor validity flag is false, the controller shall not generate a braking request and shall report INVALID_SENSOR status.&#x27;

### SYS-AEB-001

**Issue:** System-level requirement mentions &#x27;defined threshold&#x27; without specifying where or how the threshold is defined (e.g., configuration, calibration, hardcoded constant).

**Recommendation:** Document whether the threshold is a TBD engineering parameter, defined in child requirements, or a system configuration parameter. Cross-reference SW-AEB-002.

---
Requirements findings are advisory.
Build and unit tests are mandatory gates.
Human engineering review remains required.