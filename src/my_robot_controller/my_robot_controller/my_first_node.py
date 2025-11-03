#!/usr/bin/env python3
# its tells the interperator to use python3
import rclpy
# python libaray for ros2 & 
#we have to create everytime when we will create node
from rclpy.node import Node

class MyNode(Node):

    def __init__(self):
        super().__init__("first_node")  # there will be no space 
       # self.get_logger().info("hello from ros2")
#hen u wwill print once 
        self.create_timer(2.0,self.timer_callback)  # now it will print mut tims
    
    def timer_callback(self):
        self.get_logger().info("roswht")


        
def main(args=None):
    rclpy.init(args=args)  # it will start
    node =MyNode()
    rclpy.spin(node)  #by removing this node will run only once

    rclpy.shutdown()  #it will shut down the node and comm of ros2
if __name__ == '__main__':
    main()