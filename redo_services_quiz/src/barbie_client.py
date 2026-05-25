#! /usr/bin/env python3

import rospy
from redo_services_quiz.srv import BarbieMoveInCircle, BarbieMoveInCircleRequest

if __name__ == '__main__':
    rospy.init_node('barbie_service_client')

    rospy.wait_for_service('/move_in_circle')

    barbie_service = rospy.ServiceProxy('/move_in_circle', BarbieMoveInCircle)

    barbie_request = BarbieMoveInCircleRequest()

    barbie_request.side = 1.0
    barbie_request.repetitions = 2

    barbie_result = barbie_service(barbie_request)
    rospy.loginfo("Success: %s", barbie_result.success)
