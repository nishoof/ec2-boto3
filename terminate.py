# Python Program for terminating an EC2 instance

import boto3

ec2 = boto3.client('ec2', 'us-east-1')

# Terminate the instance with the specified ID
response = ec2.terminate_instances(InstanceIds=['i-03d4336b5d015a16b'])

# Print the response
print(response)
