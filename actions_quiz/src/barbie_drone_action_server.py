#! /usr/bin/env python
import rospy
import actionlib
from std_msgs.msg import Empty

# import your custom messages
from actions_quiz.msg import BarbieArdroneFeedback, BarbieArdroneResult, BarbieArdroneAction


class BarbieDroneActionServer(object):

    # create messages that are used to publish feedback/result
    _feedback = BarbieArdroneFeedback()
    _result = BarbieArdroneResult()

    def __init__(self):
        # creates the action server
        self._takeoff_pub = rospy.Publisher('/ardrone/takeoff', Empty, queue_size=1)
        self._land_pub = rospy.Publisher('/ardrone/land', Empty, queue_size=1)

        self._as = actionlib.SimpleActionServer(
            'barbie_drone_action_server',
            BarbieArdroneAction,
            self.goal_callback,
            False
        )
        self._as.start()

    def goal_callback(self, goal):
        # this callback is called when the action server is called
    
        # your code here
        r = rospy.Rate(1)

        if goal.command == 'TAKEOFF':
            self._takeoff_pub.publish(Empty())

            while not self._as.is_preempt_requested():
                self._feedback.current_action = 'TAKING OFF'
                self._as.publish_feedback(self._feedback)
                r.sleep()

            self._as.set_preempted()

        elif goal.command == 'LAND':
            self._land_pub.publish(Empty())

            self._feedback.current_action = 'LANDING'
            self._as.publish_feedback(self._feedback)
            r.sleep()

            self._as.set_succeeded(self._result)

        else:
            self._as.set_aborted()


if __name__ == '__main__':
    rospy.init_node('barbie_drone_action_server')
    BarbieDroneActionServer()
    rospy.spin()

