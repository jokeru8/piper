#!/usr/bin/env python3
# -*-coding:utf8-*-
# 注意demo无法直接运行，需要pip安装sdk后才能运行
import time
from piper_sdk import *




if __name__ == "__main__":
    piper = C_PiperInterface_V2("can0",judge_flag=True) 
    piper.ConnectPort()
    #piper.MasterSlaveConfig(0xFA, 0, 0, 0)#设为主臂
    time.sleep(0.1)
    while( not piper.EnablePiper()):
        time.sleep(0.01)
    print("使能成功!!!!")
    piper.MasterSlaveConfig(0xFA, 0, 0, 0)#设为主臂
    time.sleep(0.5)
    while(1):
        print("----GetArmJointCtrl----")
        #print(type(piper.GetArmJointCtrl().joint_ctrl))
        joint_ctrl = piper.GetArmJointCtrl().joint_ctrl
        print(joint_ctrl.joint_1)
        print(joint_ctrl.joint_2)
        print(joint_ctrl.joint_3)
        print(joint_ctrl.joint_4)
        print(joint_ctrl.joint_5)
        print(joint_ctrl.joint_6)


        print("----GetArmGripperCtrl----")
        gripper_ctrl = piper.GetArmGripperCtrl().gripper_ctrl
        print(gripper_ctrl.grippers_angle)
        time.sleep(0.1)
