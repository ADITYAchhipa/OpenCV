import ctypes

def set_volume(volume_level):
    # volume_level should be between 0 and 100
    if not 0 <= volume_level <= 100:
        raise ValueError("Volume level must be between 0 and 100")
    
    volume_level = volume_level / 100  # Convert to a float between 0.0 and 1.0
    ctypes.windll.winmm.waveOutSetVolume(0, int(volume_level * 0xFFFF))

def get_volume():
    volume = ctypes.c_uint()
    ctypes.windll.winmm.waveOutGetVolume(0, ctypes.byref(volume))
    volume_level = volume.value & 0xFFFF  # Get the lower 16 bits
    return volume_level / 0xFFFF * 100  # Convert back to percentage

# Example usage
print("Current Volume:", get_volume())
set_volume(10)  # Set volume to 50%
print("New Volume:", get_volume())
