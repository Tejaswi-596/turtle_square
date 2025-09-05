#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, Point
from turtlesim.msg import Pose
import math


class GoToGoal(Node):
    def __init__(self):
        super().__init__('go_to_goal')

        # Subscribers
        self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.create_subscription(Point, 'goal_point', self.goal_callback, 10)

        # Publisher
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        # State variables
        self.pose = None
        self.goal = None
        self.state = "IDLE"

        # Parameters
        self.goal_tolerance = 0.05       # stop closer to point
        self.angle_tolerance = 0.02      # stricter angle alignment
        self.linear_speed = 1.5
        self.angular_gain = 4.0

        self.timer = self.create_timer(0.05, self.control_loop)

    def pose_callback(self, msg: Pose):
        self.pose = msg

    def goal_callback(self, msg: Point):
        self.goal = msg
        self.state = "TURN"   # reset to turn first
        self.get_logger().info(f"🎯 New goal received: ({msg.x:.2f}, {msg.y:.2f})")

    def control_loop(self):
        if self.pose is None or self.goal is None:
            return

        vel = Twist()
        dx = self.goal.x - self.pose.x
        dy = self.goal.y - self.pose.y
        distance = math.sqrt(dx**2 + dy**2)
        target_angle = math.atan2(dy, dx)

        if self.state == "TURN":
            # calculate shortest angular difference
            angle_diff = target_angle - self.pose.theta
            angle_diff = math.atan2(math.sin(angle_diff), math.cos(angle_diff))

            if abs(angle_diff) > self.angle_tolerance:
                vel.angular.z = self.angular_gain * angle_diff
            else:
                vel.angular.z = 0.0
                self.state = "MOVE"
                self.get_logger().info("✅ Aligned → Moving forward")

        elif self.state == "MOVE":
            if distance > self.goal_tolerance:
                vel.linear.x = self.linear_speed
            else:
                vel.linear.x = 0.0
                self.state = "IDLE"
                self.get_logger().info(f"🏁 Reached goal: ({self.goal.x:.2f}, {self.goal.y:.2f})")

        self.cmd_pub.publish(vel)


def main(args=None):
    rclpy.init(args=args)
    node = GoToGoal()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
