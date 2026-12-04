import pygame

from constants import Inputs
from entities.car import Car


class CarTrackEnv:
    def __init__(self, track, continuous):
        self.continuous = continuous
        self.track = track
        self.car = None
        self.actions = (Inputs(i) for i in range(16))
        self._lap_progress = 0.0
        self._laps_completed = 0

    def reset(self):
        self.car = Car(self.track.start, self.track.tangent(self.track.start))
        self._lap_progress = 0.0
        self._laps_completed = 0
        return self.get_state()

    def step(self, action):
        """
        Take one step in the environment
        Param:
            action:
        Return:
            next_state: The next state
            reward: Immediate reward
            done: Whether the car left the track or completed a lap
        """

        previous_pos = self.car.pos.copy()
        self.car.update(1 / 60, action)

        next_state = self.get_state()
        reward_state = next_state

        # Checks if within half track width radius circle from nearest point
        terminated = abs(reward_state[1]) > self.track.width / 2

        nearest_point = self.track.nearest_point(self.car.pos)
        forward_distance = (self.car.pos - previous_pos).dot(
            self.track.tangent(nearest_point)
        )
        progress_delta = forward_distance / self.track.length

        lap_completed = False
        if not terminated:
            self._lap_progress += max(progress_delta, 0)
            if self._lap_progress >= 1.0:
                self._lap_progress -= 1.0
                self._laps_completed += 1
                lap_completed = True

        reward = self.calc_reward(
            reward_state,
            terminated,
            progress_delta,
            lap_completed,
        )

        return next_state, reward, terminated or lap_completed

    def get_state(self):
        """
        Get current state for car
        Return:
            tuple:
                vel: Scalar car velocity
                trackline_distance: Signed distance between car and nearest trackline point
                angle_diff: Difference in angle between car's heading and the trackline tangent at the nearest point
                track_progress: Percent progress around track at nearest point
        """

        # Nearest trackline point to car
        nearest_point = self.track.nearest_point(self.car.pos)

        car_heading = pygame.Vector2(0.0, -1.0).rotate(self.car.angle)
        tangent = self.track.tangent(nearest_point)

        # Angle between car's heading and trackline tangent at nearest point
        angle_diff = tangent.angle_to(car_heading)
        angle_diff = (angle_diff + 180) % 360 - 180

        lateral_offset = self.car.pos - nearest_point
        normal = tangent.rotate(-90)
        signed_distance = lateral_offset.dot(normal)

        if self.continuous:
            state = (
                self.car.vel,
                signed_distance,
                angle_diff,
                self.track.progress(nearest_point),
            )
        # Create discretized state for use with Q Table
        else:
            state = (
                20 * round(self.car.vel / 20),
                20 * round(signed_distance / 20),
                30 * round(angle_diff / 30),
                round(self.track.progress(nearest_point) * 100),
            )

        return state

    def calc_reward(
        self,
        state,
        terminated,
        progress_delta=0.0,
        lap_completed=False,
    ):
        """
        Reward alignment and progress along the track centerline.
        Param:
            state: Tuple containing current state of car
            terminated: Whether current episode is terminated
            progress_delta: Forward displacement normalized by track length
        Return:
            reward: Immediate reward for next state
        """

        _, trackline_distance, angle_diff, _ = state

        if lap_completed:
            return 100
        if terminated:
            return -100

        distance_ratio = abs(trackline_distance) / (self.track.width / 2)
        alignment_ratio = abs(angle_diff) / 180
        return (
            50 * progress_delta
            - 0.05
            - 5 * distance_ratio * distance_ratio
            - 0.5 * alignment_ratio * alignment_ratio
        )
