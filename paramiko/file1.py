from paramiko import SSHClient, AutoAddPolicy

client = SSHClient()
### Load host keys
# client.load_host_keys("C:/Users/Admin/.ssh/")
# client.load_host_keys("C:\\Users\\Admin\\.ssh\\know_hosts")
client.load_system_host_keys()
#
# # Known host policy
# client.set_missing_host_key_policy(AutoAddPolicy())

# Client connect
client.connect("192.168.100.4", username='nik', password='knitkin10(!')
stdin, stdout, stderr = client.exec_command('hostname')

output = stdout.read().decode('utf-8')

print(output)
# print(type(stdin))
# print(type(stdout))
# print(type(stderr))

stdin.write("Hello world")
stdin.channel.shutdown_write()

stdin.close()
stdout.close()
stderr.close()