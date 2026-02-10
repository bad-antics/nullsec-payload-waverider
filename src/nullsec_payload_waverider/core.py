"""WaveRider Signal Analysis"""
import json,time,subprocess,re

class SignalAnalyzer:
    def scan_channels(self,interface="wlan1mon"):
        results=[]
        for ch in [1,6,11,36,40,44,48]:
            results.append({"channel":ch,"band":"2.4GHz" if ch<=14 else "5GHz","status":"scan_ready"})
        return results
    
    def parse_iwlist(self,output):
        networks=[]
        cells=output.split("Cell ")
        for cell in cells[1:]:
            net={}
            mac=re.search(r"Address: ([0-9A-F:]+)",cell)
            ssid=re.search(r'ESSID:"([^"]*)"',cell)
            signal=re.search(r"Signal level[=:](-?\d+)",cell)
            channel=re.search(r"Channel[=:]?(\d+)",cell)
            if mac: net["bssid"]=mac.group(1)
            if ssid: net["ssid"]=ssid.group(1)
            if signal: net["signal"]=int(signal.group(1))
            if channel: net["channel"]=int(channel.group(1))
            if net: networks.append(net)
        return networks
    
    def channel_utilization(self,networks):
        usage={}
        for net in networks:
            ch=net.get("channel",0)
            usage[ch]=usage.get(ch,0)+1
        return {"channel_usage":usage,"busiest":max(usage,key=usage.get) if usage else None,
                "quietest":min(usage,key=usage.get) if usage else None}
