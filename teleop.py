#!/usr/bin/env python3
# -*-coding:utf8-*-
# 注意demo无法直接运行，需要pip安装sdk后才能运行
import time
from piper_sdk import *
from utils.util import get_joint

if __name__ == "__main__":
    piper_1 = C_PiperInterface_V2("piper_1_can",judge_flag=True) 
    piper_2 = C_PiperInterface_V2("piper_2_can",judge_flag=True) 
    
    piper_1.ConnectPort()
    piper_2.ConnectPort()
    
    time.sleep(0.1)

    piper_1.MotionCtrl_1(0x02,0,0)
    time.sleep(0.6)
    piper_2.MotionCtrl_1(0x02,0,0)
    time.sleep(0.6)

    while( not piper_1.EnablePiper()):
        time.sleep(0.01)
    print("piper_1 使能成功!!!!")

    while( not piper_2.EnablePiper()):
        time.sleep(0.01)
    print("piper_2 使能成功!!!!")

    
    piper_1.MasterSlaveConfig(0xFA, 0, 0, 0)#piper_1 设为主臂
    time.sleep(0.3)
    piper_2.MasterSlaveConfig(0xFC, 0, 0, 0)#piper_2 设为从臂
    time.sleep(0.3)
    
    piper_2.MotionCtrl_2(0x01, 0x01, 50)
    time.sleep(0.5)

    #go zero
    piper_2.JointCtrl(0, 0, 0, 0, 0, 0)
    time.sleep(1)

    while(1):
        print('piper_1:')
        joint_ctrl = piper_1.GetArmJointCtrl().joint_ctrl
        joint = get_joint(joint_ctrl)
        gripper_ctrl = piper_1.GetArmGripperCtrl().gripper_ctrl
        #print(piper_1.GetArmJointCtrl())
        print('joint',joint)
        print('gripper_ctrl',gripper_ctrl)

        print('piper_2:')
        joint_0 = joint[0]
        joint_1 = joint[1]
        joint_2 = joint[2]
        joint_3 = joint[3]
        joint_4 = joint[4]
        joint_5 = joint[5]


        piper_2.JointCtrl(joint_0, joint_1, joint_2, joint_3, joint_4, joint_5)
        piper_2.GripperCtrl(gripper_ctrl.grippers_angle, 1000, 0x01, 0)
        print(piper_2.GetArmJointMsgs())
        print(piper_2.GetArmGripperMsgs())

        

        time.sleep(0.05)
