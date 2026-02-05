# Python Program for creating an EC2 instance

import boto3

ec2 = boto3.client('ec2', 'us-east-1')

# Function for running instances
response = ec2.run_instances(InstanceType='t2.micro',
                         MaxCount=1,
                         MinCount=1,
                         ImageId='ami-0532be01f26a3de55')
print(response)
