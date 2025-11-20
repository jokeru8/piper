#!/usr/bin/env python3
# -*-coding:utf8-*-
# 注意demo无法直接运行，需要pip安装sdk后才能运行
import time
from piper_sdk import *

if __name__ == "__main__":
    piper = C_PiperInterface_V2("can0",judge_flag=True) 
    piper.ConnectPort()
    while( not piper.EnablePiper()):
        time.sleep(0.01)
    print("使能成功!!!!")

    piper.MasterSlaveConfig(0xFC, 0, 0, 0)#设为从臂
    piper.GripperCtrl(0,1000,0x01, 0)
    position = [0,0,0,0,0,0,0]

    time.sleep(0.5)
    piper.MotionCtrl_2(0x01, 0x01, 100, 0x00)
    
    while(True):

        position = [-2100,12204,-8373,-8325,10862,-7835,28300]

        
        joint_0 = position[0]
        joint_1 = position[1]
        joint_2 = position[2]
        joint_3 = position[3]
        joint_4 = position[4]
        joint_5 = position[5]
        joint_6 = position[6]
        
        piper.JointCtrl(joint_0, joint_1, joint_2, joint_3, joint_4, joint_5)
        piper.GripperCtrl(abs(joint_6), 1000, 0x01, 0)


        print(piper.GetArmJointMsgs())
        print(piper.GetArmGripperMsgs())
        time.sleep(0.01)
