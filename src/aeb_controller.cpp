#include "aeb_controller.h"
#include <cmath>
#include <limits>

namespace aeb {
Output AebController::evaluate(const Input& input) const {
    const double infinity = std::numeric_limits<double>::infinity();

    // SW-AEB-004: Validate incoming sensor data.
    if (!input.sensor_valid || !std::isfinite(input.distance_m) || !std::isfinite(input.closing_velocity_mps) || input.distance_m < 0.0) {
        return {
            infinity,
            false,
            Status::InvalidInput
        };
    }

    // SW-AEB-005: No approaching collision.
    if (input.closing_velocity_mps <= 0.0) {
        return {
            infinity,
            false,
            Status::Monitoring
        };
    }

    // SW-AEB-001: Calculate Time to Collision.
    const double ttc =
        input.distance_m / input.closing_velocity_mps;

    // SW-AEB-002: Evaluate braking threshold.
    if (ttc <= kTtcThreshold) {
        return {
            ttc,
            true,
            Status::BrakeRequested
        };
    }

    // SW-AEB-003: Continue monitoring.
    return {
        ttc,
        false,
        Status::Monitoring
    };
}

}  // namespace aeb
