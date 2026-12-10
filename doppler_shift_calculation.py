
import numpy as np
import matplotlib.pyplot as plt

# 1. Define constants
c = 3e8

# 2. Get user inputs
fc = float(input("Enter Carrier Frequency (GHz): ")) * 1e9
v_kmh = float(input("Enter Mobile Speed (km/h): "))
theta = float(input("Enter Movement Angle (degrees): "))

# 3. Convert speed
v = v_kmh / 3.6

# 4. Calculate wavelength
wavelength = c / fc

# 5. Calculate Doppler Shift
theta_rad = np.radians(theta)
fd = (v / wavelength) * np.cos(theta_rad)

# 6. Calculate received frequency
fr = fc + fd

# 7. Calculate coherence time
if abs(fd) > 0:
    tc = 1 / abs(fd)
else:
    tc = float("inf")

# 8. Classify fading
# Demonstration threshold: 0.01 seconds
threshold = 0.01

if tc < threshold:
    fading = "Fast Fading"
else:
    fading = "Slow Fading"

# 9. Display results
print("\n========== RESULTS ==========")
print("Wavelength:", wavelength, "m")
print("Doppler Shift:", round(fd, 2), "Hz")
print("Received Frequency:", round(fr, 2), "Hz")

if np.isinf(tc):
    print("Coherence Time: Infinite (approximation)")
else:
    print("Coherence Time:", round(tc, 6), "seconds")

print("Channel Classification:", fading)

# 10. Plot Doppler Shift vs Angle
angles = np.arange(0, 181, 1)
angles_rad = np.radians(angles)

fd_angles = (v / wavelength) * np.cos(angles_rad)

plt.figure()
plt.plot(angles, fd_angles)
plt.title("Doppler Shift vs Angle")
plt.xlabel("Angle (Degrees)")
plt.ylabel("Doppler Shift (Hz)")
plt.grid()
plt.show()

# 11. Plot Doppler Shift vs Speed
speeds_kmh = np.arange(0, 151, 5)
speeds = speeds_kmh / 3.6

fd_speeds = (speeds / wavelength) * np.cos(theta_rad)

plt.figure()
plt.plot(speeds_kmh, fd_speeds)
plt.title("Doppler Shift vs Speed")
plt.xlabel("Speed (km/h)")
plt.ylabel("Doppler Shift (Hz)")
plt.grid()
plt.show()
