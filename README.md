# piper teleop

## 连接机械臂

"3-7.1:1.0"根据输出的can端口号改为自己的

````
conda activate lerobot
bash find_all_can_port.sh
bash can_activate.sh can_master 1000000 "3-7.1:1.0"
bash can_activate.sh can_follower 1000000 "3-7.2:1.0"
````

## teleop
````
python teleop.py
````
