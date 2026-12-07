#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist

if __name__ == '__main__':
    rospy.init_node('draw_circle')
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(10)
    twist = Twist()
    twist.linear.x = 2.0
    twist.angular.z = 1.0
    while not rospy.is_shutdown():
        pub.publish(twist)
        rate.sleep()
