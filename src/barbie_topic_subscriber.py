#!/usr/bin/env/python

import rospy
from geometry_msgs.msg import Twist

def callback(msg):
	print(msg.data)

rospy.init_node('barbie_topic_subscriber')
barbie_sub = rospy.Subscriber('/scan', Twist, callback)

barbie_scans = barbie_sub.msg

if (barbie_scans[0] > 1):
	move_forward()
else:
	move_left()
if barbie_scans[90] < 1:
	move_left()
else if barbie_scane[270] < 1:
	move_right()

rospy.spin()
