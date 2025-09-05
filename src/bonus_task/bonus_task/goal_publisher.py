#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
from turtlesim.msg import Pose
import math

class GoalPublisher(Node):
    def __init__(self):
        super().__init__('goal_publisher')
        self.publisher_ = self.create_publisher(Point, 'goal_point', 10)
        self.pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)

        self.current_pose = Pose()
        self.goal_tolerance = 0.1  # how close is “close enough”

        # Square coordinates
        self.square_points = [
            (5.0, 5.0),
            (7.0, 5.0),
            (7.0, 7.0),
            (5.0, 7.0),
            (5.0, 5.0)
        ]

        self.goal_index = 0
        self.timer = self.create_timer(0.5, self.publish_next_goal)  # publish every 0.5s

    def pose_callback(self, msg):
        self.current_pose = msg

    def publish_next_goal(self):
        if self.goal_index < len(self.square_points):
            goal_x, goal_y = self.square_points[self.goal_index]
            distance = math.sqrt((goal_x - self.current_pose.x)**2 +
                                 (goal_y - self.current_pose.y)**2)

            if distance < self.goal_tolerance:
                self.get_logger().info(f"✅ Reached goal {self.goal_index+1}: ({goal_x}, {goal_y})")
                self.goal_index += 1
                if self.goal_index >= len(self.square_points):
                    self.get_logger().info("🎉 All goals reached. Square completed!")
                    return

            # Publish current goal
            goal_msg = Point()
            goal_msg.x, goal_msg.y, goal_msg.z = self.square_points[self.goal_index][0], self.square_points[self.goal_index][1], 0.0
            self.publisher_.publish(goal_msg)
            self.get_logger().info(f"📌 Publishing goal: ({goal_msg.x}, {goal_msg.y})")

def main(args=None):
    rclpy.init(args=args)
    node = GoalPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
