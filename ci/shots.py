# Prints JSON matrix of shots for an episode: [{"shot":"d01","n":111},...]
import json, sys
ep, cuts = sys.argv[1], sys.argv[2]
T = [float(x) for x in open(f"{ep}/{cuts}").read().split()]
print(json.dumps([{"shot": f"d{i:02d}", "n": round((T[i] - T[i-1]) * 30)} for i in range(1, len(T))]))
