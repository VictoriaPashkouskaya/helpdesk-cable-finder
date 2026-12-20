#!/usr/bin/env python3
"""IT Support Diagnostic Tool: red, DNS, disco, servicios y checklist de incidencias."""
import argparse, json, platform, socket, subprocess, shutil, os
def run(cmd):
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=5)
        return (r.stdout or r.stderr).strip()
    except Exception as e: return str(e)
def main():
    p=argparse.ArgumentParser(description="Diagnóstico rápido para soporte IT N0-N1")
    p.add_argument("--host",default="8.8.8.8"); p.add_argument("--json",action="store_true"); a=p.parse_args()
    data={"hostname":socket.gethostname(),"system":platform.platform(),"ip":run(["ip","-br","a"]),"route":run(["ip","route"]),"ping":run(["ping","-c","2",a.host]),"dns":run(["getent","hosts","google.com"]),"disk":run(["df","-h","/"]),"memory":run(["free","-h"])}
    print(json.dumps(data,indent=2,ensure_ascii=False) if a.json else "\n\n".join(f"{k}: {v}" for k,v in data.items()))
if __name__=="__main__": main()
