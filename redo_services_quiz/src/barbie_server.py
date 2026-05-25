#! /usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
from redo_services_quiz.srv import BarbieMoveInCircle, BarbieMoveInCircleResponse

def barbie_callback(request):
    barbie_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    barbie_rate = rospy.Rate(10)

    barbie_radius = request.side
    barbie_repetitions = request.repetitions

    if barbie_radius <= 0 or barbie_repetitions <= 0:
        return MoveInCircleResponse(success=False)

    barbie_linear = 0.3
    barbie_angular = barbie_linear / barbie_radius

    barbie_twist = Twist()
    barbie_twist.linear.x = barbie_linear
    barbie_twist.angular.z = barbie_angular

    barbie_stop = Twist()

    barbie_duration = (2 * 3.14159 * barbie_radius / barbie_linear)

    for i in range(barbie_repetitions):
        barbie_start = rospy.Time.now()
        while (rospy.Time.now() - barbie_start).to_sec() < barbie_duration:
            barbie_pub.publish(barbie_twist)
            barbie_rate.sleep()

    barbie_pub.publish(barbie_stop)
    return MoveInCircleResponse(success=True)

if __name__ == '__main__':
    rospy.init_node('barbie_service_server')
    barbie_service = rospy.Service("/move_in_circle", BarbieMoveInCircle, barbie_callback)
    rospy.spin()
