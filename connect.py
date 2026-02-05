# Python Program for creating a connection

import boto3

ec2 = boto3.client('ec2', 'us-east-1')

# This function will describe all the instances with their current state 
response = ec2.describe_instances()
print(response)
