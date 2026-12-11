# Automatic Emergency Braking (AEB) Requirements

## Project Scope

This project demonstrates requirements engineering, automated software verification, and CI/CD integration.

It is a simulated educational component and is not intended for deployment in a real vehicle.

## Vehicle-Level Requirements

### VEH-AEB-001
The vehicle shall provide an emergency braking system that detects potential frontal collisions and automatically applies the brakes to reduce impact severity.

## System-Level Requirements

### SYS-AEB-001
Parent: VEH-AEB-001

The system shall evaluate frontal collision risk using object distance and closing velocity.

### SYS-AEB-002
Parent: VEH-AEB-001

The system shall generate a simulated emergency braking request when collision risk exceeds a defined threshold.

## Component-Level Requirements

### CMP-AEB-001
Parent: SYS-AEB-001

The AEB controller shall receive object distance in meters, closing velocity in meters per second, and sensor validity.

## Software-Level Requirements

### SW-AEB-001
Parent: CMP-AEB-001

The controller shall calculate Time to Collision (TTC) as object distance divided by positive closing velocity.

### SW-AEB-002
Parent: SYS-AEB-002

For this demonstration, the controller shall generate a simulated braking request when TTC is less than or equal to 2.0 seconds and sensor data is valid.

### SW-AEB-003
Parent: SYS-AEB-002

The controller shall not generate a simulated braking request when TTC is greater than 2.0 seconds.

### SW-AEB-004
Parent: CMP-AEB-001

The controller shall return an invalid-input status for invalid sensor data, negative distance, or non-finite numerical inputs.

### SW-AEB-005
Parent: CMP-AEB-001

When closing velocity is zero or negative, the controller shall report no approaching collision and shall not generate a simulated braking request.

## Intentionally Incomplete Requirement

### SW-AEB-006
Parent: SYS-AEB-002

The system shall respond quickly and reliably when a dangerous situation occurs.

## Notes

SW-AEB-006 is intentionally ambiguous so that the AI requirements checker can identify missing timing criteria, undefined terminology, and non-measurable acceptance criteria.
The 2.0-second threshold is an illustrative demo parameter, not an approved automotive safety calibration.
