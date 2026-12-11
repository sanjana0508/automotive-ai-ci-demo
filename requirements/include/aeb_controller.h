#ifndef AEB_CONTROLLER_H
#define AEB_CONTROLLER_H

namespace aeb {
enum class Status {
    Monitoring,
    BrakeRequested,
    InvalidInput
};

struct Input {
    double distance_m;
    double closing_velocity_mps;
    bool sensor_valid;
};

struct Output {
    double ttc_seconds;
    bool brake_requested;
    Status status;
};

class AebController {
public:
    static constexpr double kTtcThreshold = 2.0;

    Output evaluate(const Input& input) const;
};

}  // namespace aeb

#endif
