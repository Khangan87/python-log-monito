import yaml
with open("servers.yaml", "r") as file:
    data = yaml.safe_load(file)
    

def check_resource(usage):
    if usage>80:
        return"CRITICAL"
    elif usage>65:
        return "WARNING"
    else:
        return "Normal"
        
for server in data['server']:
    print(f"\nServer Name: {server['name']}")
    cpu_status = check_resource(server['cpu'])
    memory_status = check_resource(server['memory'])
    disk_status = check_resource(server['disk']) 
    print(f"Disk Status: {server['disk']}% - {disk_status}")
    print(f"CPU Status: {server['cpu']}% - {cpu_status}")
    print(f"Memory Status: {server['memory']}% - {memory_status}")       