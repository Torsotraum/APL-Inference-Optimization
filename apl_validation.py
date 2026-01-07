import time
def analyze_signal_quality(i):
    n = ["bitte", "vielleicht", "eigentlich", "man müsste", "bla"]
    t = i.lower().split()
    s = 1.0 - (sum(1 for x in t if x in n) / len(t)) if t else 0
    return s
def energy_gating_inference(i):
    s = analyze_signal_quality(i)
    e, d = 100 * s, 1.20 + (1.15 * s)
    print(f"SNR: {s*100:.1f}% | Energy: {e:.1f}% | Density: {d:.2f} bit/tk")
if __name__ == "__main__":
    energy_gating_inference("Fuehre prozessuale Update Signal-Schleife v1.1.0 durch")
