teeth_numbers = [
        10,
        15,
        20,
        25,
        30,
        ]

pitch_patterns = []
for z1 in teeth_numbers:
    for z2 in teeth_numbers:
        pitch = 4 * (z1 + z2)
        if pitch not in pitch_patterns:
            pitch_patterns.append(pitch)

print(pitch_patterns)
