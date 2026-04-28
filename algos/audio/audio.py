################ SNIPPET 1 #############################
# from playsound import playsound
# playsound('roar.wav')
################ SNIPPET 2############################
# import simpleaudio as sa
#
# filename = 'roar.wav'
# wave_obj = sa.WaveObject.from_wave_file(filename)
# play_obj = wave_obj.play()
# play_obj.wait_done()
################## SNIPPET 3 #########################
# import numpy as np
# import simpleaudio as sa
#
# frequency = 440  # Our played note will be 440 Hz
# fs = 44100  # 44100 samples per second
# seconds = 1  # Note duration of 3 seconds
#
# # Generate array with seconds*sample_rate steps, ranging between 0 and seconds
# t = np.linspace(0, seconds, seconds * fs, False)
#
# # Generate a 440 Hz sine wave
# note = np.sin(frequency * t * 2 * np.pi)
#
# # Ensure that highest value is in 16-bit range
# audio = note * (2**15 - 1) / np.max(np.abs(note))
# # Convert to 16-bit data
# audio = audio.astype(np.int16)
#
# # Start playback
# play_obj = sa.play_buffer(audio, 1, 2, fs)
#
# # Wait for playback to finish before exiting
# play_obj.wait_done()
################### SNIPPET 4 ##########################
import numpy as np
import simpleaudio as sa

frequencies = [261.63, 329.63, 392.00]  # C4, E4, G4
fs = 44100
seconds = 2
t = np.linspace(0, seconds, seconds * fs, False)
chord = np.sum([np.sin(f * t * 2 * np.pi) for f in frequencies], axis=0)
audio = chord * (2 ** 15 - 1) / np.max(np.abs(chord))
audio = audio.astype(np.int16)
play_obj = sa.play_buffer(audio, 1, 2, fs)
play_obj.wait_done()
