import math
import time

class DifferentialDriveBot:
    def __init__(self, x=0.0, y=0.0, theta=0.0):
        self.x = x          # X position (meters)
        self.y = y          # Y position (meters)
        self.theta = theta  # Heading angle (radians)

    def move_step(self, v, omega, dt=0.1):
        """Update robot pose given linear velocity (v) and angular velocity (omega)."""
        self.x += v * math.cos(self.theta) * dt
        self.y += v * math.sin(self.theta) * dt
        self.theta += omega * dt
        # Normalize angle to [-pi, pi]
        self.theta = math.atan2(math.sin(self.theta), math.cos(self.theta))

    def navigate_to(self, target_x, target_y, tolerance=0.05):
        """Simple proportional controller to drive toward a goal."""
        while True:
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.hypot(dx, dy)

            if distance < tolerance:
                print(f"Reached target ({target_x}, {target_y})!")
                break

            desired_theta = math.atan2(dy, dx)
            angle_error = math.atan2(
                math.sin(desired_theta - self.theta),
                math.cos(desired_theta - self.theta)
            )

            # Proportional gains
            v = min(0.5, 0.8 * distance)      # Linear velocity
            omega = 2.0 * angle_error         # Angular velocity

            self.move_step(v, omega)
            print(f"Pos: ({self.x:.2f}, {self.y:.2f}) | Heading: {math.degrees(self.theta):.1f}°")
            time.sleep(0.05)

if __name__ == "__main__":
    bot = DifferentialDriveBot()
    bot.navigate_to(target_x=3.0, target_y=4.0)

   