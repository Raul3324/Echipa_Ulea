#!/usr/bin/env/python

import rospy
from std_msgs.msg import Int32
from geometry_msgs.msg import Twist

rospy.init_node('barbie_topic_publisher')

barbie_pub = rospy.Publisher('/cmd-vel', Twist, queue_size=1)
barbie_rate = rospy.rate(2)

barbie_twist = Twist()

while not rospy.is_shutdown():
	if move_forward():
		twist.linear.x = 0.2
		twist.angular.z = 0
	if move_left():
		twist.linear.x = 0
		twist.angular.z = 0.2
	if move_right():
		twist.linear.x = 0
		twist.angular.z = -0.2
	else:
		twist.linear.x = 0
		twist.angular.z = 0

	barbie_pub.publish(twist)

	rate.sleep()
