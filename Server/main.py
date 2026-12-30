import subprocess
import json

checkDevices = subprocess.run("smartctl --scan", capture_output=True, text=True)

devices = checkDevices.stdout.splitlines()
print(devices)
deviceDetails = []

class smartctl:
    @staticmethod
    def detailsCheck(path:str, dtype:str):
        result = subprocess.run(["smartctl","-i","-d",dtype,"-T","permissive", path], capture_output=True,text=True)
        return result.stdout
    
    @staticmethod
    def healthCheck(path:str, dtype:str):
        result = subprocess.run(["smartctl","-H",'-d',dtype,path], capture_output=True, text=True)
        return result.stdout

def smartctlCheck(diskPath:str, dtype:str):
    result = subprocess.run(["smartctl","-a","-j","-H","-d", dtype,diskPath], capture_output=True, text=True)
    return result.stdout





for device in devices :
    
    deviceInfo = smartctlCheck(device.split()[0],device.split()[2])
    info = json.loads(deviceInfo)

    if info.get("smart_status", {}).get("passed") is False:
        continue

    deviceDetails.append({"model":info["model_name"],"storage":info["user_capacity"]["bytes"]})
    

print(deviceDetails)