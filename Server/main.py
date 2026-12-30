import subprocess

checkDevices = subprocess.run("smartctl --scan", capture_output=True, text=True)

devices = checkDevices.stdout.splitlines()
print(devices)
deviceDetails = []

def deviceDetailsCheck(path:str, dtype:str):
    result = subprocess.run(["smartctl","-i","-d",dtype,"-T","permissive", path], capture_output=True,text=True)
    return result.stdout

for device in devices :
    deviceInfo = deviceDetailsCheck(device.split()[0],device.split()[2])
    print(deviceInfo)

