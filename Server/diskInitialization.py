import psutil

for disk in psutil.disk_partitions(all=True):
    print(disk)
    print("-----------------------------------",disk.opts.split(",")[1],"-----------------------------------")
    try:
        usage = psutil.disk_usage(disk.mountpoint)

        print("Device:",disk.device)
        print("Mount path: ", disk.mountpoint)
        print("Filesystem: ", disk.fstype)
        print("Total: ", usage.total)
        print("Available:", usage.free)
        print("Used percentage:", usage.percent)
        print("-------------------")

    except OSError:
        continue