import cv2
import numpy as np
import random

# Window size
width, height = 800, 600

# Create black background
frame = np.zeros((height, width, 3), dtype=np.uint8)

# Generate raindrops (x, y positions)
num_drops = 300
raindrops = [[random.randint(0, width), random.randint(0, height)] for _ in range(num_drops)]

while True:
    # Create a new frame
    frame = np.zeros((height, width, 3), dtype=np.uint8)

    for drop in raindrops:
        x, y = drop
        length = random.randint(10, 20)

        # Draw raindrop (blue line)
        cv2.line(frame, (x, y), (x, y + length), (255, 255, 255), 1)

        # Move raindrop down
        drop[1] += random.randint(5, 15)

        # Reset raindrop when it goes out of frame
        if drop[1] > height:
            drop[0] = random.randint(0, width)
            drop[1] = random.randint(-20, -1)

    # Show animation
    cv2.imshow("Rain Animation 🌧️", frame)

    # Break on 'q' key
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
