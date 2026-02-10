from nullsec_payload_waverider.core import SignalAnalyzer
s=SignalAnalyzer()
channels=s.scan_channels()
print(f"Channels to scan: {len(channels)}")
for c in channels[:3]: print(f"  Ch {c['channel']} ({c['band']})")
