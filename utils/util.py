from piper_sdk import *

def get_joint(joint_ctrl):
    joint_1 = joint_ctrl.joint_1
    joint_2 = joint_ctrl.joint_2
    joint_3 = joint_ctrl.joint_3
    joint_4 = joint_ctrl.joint_4
    joint_5 = joint_ctrl.joint_5
    joint_6 = joint_ctrl.joint_6
    ret = [joint_1,joint_2,joint_3,joint_4,joint_5,joint_6]
    return ret
    



