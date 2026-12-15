# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import numpy as np
import os
from matplotlib.widgets import Slider
import matplotlib.pyplot as plt
import pco

# cam= pco.Camera()
with pco.Camera() as cam:
    cam.configuration = {'exposure time': 1/20,
                        'roi': (1, 1, 512, 512),
                        'timestamp': 'ascii',
                        'pixel rate': 100_000_000,
                        'trigger': 'auto sequence',
                        'acquire': 'auto',
                        'metadata': 'on',
                        'binning': (4, 4)}   
    cam.record(10)
    # image, meta = cam.image()
    # plt.imshow(image, cmap='gray')
    # plt.show()
    tt=cam.images()

mov=np.array(tt[0])  
   
            # plt.rcParams["figure.figsize"] = [7.50, 3.50]
fig, ax = plt.subplots()

indexes = np.arange(1, len(mov)+1,1)

img = ax.imshow(mov[0,:,:])

axcolor = 'yellow'
ax_slider = plt.axes([0.20, 0.01, 0.65, 0.03], facecolor=axcolor)
slider = Slider(ax_slider, 'Slide->', 1, len(mov), valstep=indexes, valinit=0)
def update(val):
   im=ax.imshow(mov[slider.val-1])
slider.on_changed(update)
plt.show()