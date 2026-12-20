import socket, platform, subprocess, sys
print("Kaixo! Helpdesk Cable Finder")
print("Host:", socket.gethostname(), platform.system())
for cmd in [["ping","-c","1","8.8.8.8"],["ip","-br","a"]]:
    try: print(subprocess.run(cmd,capture_output=True,text=True,timeout=3).stdout)
    except Exception as e: print(cmd,e)
print("Checklist: cable, wifi, reinicio, impresora, usuario calmado")
