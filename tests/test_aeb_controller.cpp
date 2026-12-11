#include <gtest/gtest.h>
#include "aeb_controller.h"
#include <cmath>
#include <fstream>
#include <limits>

using namespace aeb;

// SW-AEB-001
TEST(AebTest, CalculateTTC) {
    AebController controller;
    auto result = controller.evaluate({30.0, 10.0, true});

    EXPECT_DOUBLE_EQ(result.ttc_seconds, 3.0);
}

// SW-AEB-003
TEST(AebTest, SafeDistance) {
    AebController controller;
    auto result = controller.evaluate({50.0, 10.0, true});

    EXPECT_FALSE(result.brake_requested);
    EXPECT_EQ(result.status, Status::Monitoring);
}

// SW-AEB-002
TEST(AebTest, EmergencyBraking) {
    AebController controller;
    auto result = controller.evaluate({10.0, 10.0, true});

    EXPECT_TRUE(result.brake_requested);
    EXPECT_EQ(result.status, Status::BrakeRequested);
}

// SW-AEB-002
TEST(AebTest, ExactThreshold) {
    AebController controller;
    auto result = controller.evaluate({20.0, 10.0, true});

    EXPECT_DOUBLE_EQ(result.ttc_seconds, 2.0);
    EXPECT_TRUE(result.brake_requested);
}

// SW-AEB-003
TEST(AebTest, AboveThreshold) {
    AebController controller;
    auto result = controller.evaluate({20.1, 10.0, true});

    EXPECT_FALSE(result.brake_requested);
}

// SW-AEB-005
TEST(AebTest, ZeroClosingVelocity) {
    AebController controller;
    auto result = controller.evaluate({30.0, 0.0, true});

    EXPECT_TRUE(std::isinf(result.ttc_seconds));
    EXPECT_FALSE(result.brake_requested);
}

// SW-AEB-005
TEST(AebTest, ObjectMovingAway) {
    AebController controller;
    auto result = controller.evaluate({30.0, -5.0, true});

    EXPECT_FALSE(result.brake_requested);
}

// SW-AEB-004
TEST(AebTest, InvalidSensor) {
    AebController controller;
    auto result = controller.evaluate({10.0, 10.0, false});

    EXPECT_FALSE(result.brake_requested);
    EXPECT_EQ(result.status, Status::InvalidInput);
}

// SW-AEB-004
TEST(AebTest, NegativeDistance) {
    AebController controller;
    auto result = controller.evaluate({-10.0, 10.0, true});

    EXPECT_EQ(result.status, Status::InvalidInput);
}

// SW-AEB-004
TEST(AebTest, NonFiniteInput) {
    AebController controller;

    auto result = controller.evaluate({
        std::numeric_limits<double>::quiet_NaN(),
        10.0,
        true
    });

    EXPECT_EQ(result.status, Status::InvalidInput);
}

// SW-AEB-001, SW-AEB-002, SW-AEB-003
TEST(AebTest, NominalApproachScenario) {
    AebController controller;

    std::ofstream csv("nominal_data.csv");
    ASSERT_TRUE(csv.is_open());

    csv << "time_s,distance_m,expected_ttc,"
           "actual_ttc,expected_brake,actual_brake\n";

    const double distances[] = {
        60.0, 50.0, 40.0, 30.0, 20.0, 10.0
    };

    const double expected_ttc[] = {
        6.0, 5.0, 4.0, 3.0, 2.0, 1.0
    };

    const bool expected_brake[] = {
        false, false, false, false, true, true
    };

    for (int i = 0; i < 6; ++i) {
        auto result = controller.evaluate({
            distances[i], 10.0, true
        });

        EXPECT_NEAR(
            result.ttc_seconds,
            expected_ttc[i],
            0.001
        );

        EXPECT_EQ(
            result.brake_requested,
            expected_brake[i]
        );

        csv << i << ","
            << distances[i] << ","
            << expected_ttc[i] << ","
            << result.ttc_seconds << ","
            << expected_brake[i] << ","
            << result.brake_requested << "\n";
    }
}
