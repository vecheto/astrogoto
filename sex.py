import matplotlib.pyplot as plt
from matplotlib import rcParams
from astropy.io import fits
from matplotlib.patches import Ellipse
import pandas as pd
import os
import numpy as np

work_path = './Observaciones/g3/'

filtro = 'b'

image_path = work_path + filtro + '_cal.fits'

# Load Image and Sextractor
image = fits.open(image_path)[0].data
bashCommand = "source-extractor " + image_path
os.system(bashCommand)
results = np.loadtxt('./results.cat')
objects = pd.DataFrame(results, columns = np.loadtxt('./default.param',dtype='str', usecols=0))

# Plot Image and Sources
ig, ax = plt.subplots(figsize=(8,8))
#m, s = np.mean(image), np.std(image)
im = ax.imshow(image, interpolation='nearest', cmap='gray',
               vmin=1000, vmax=2000, 
               origin='lower')
for i in objects.index:
    e = Ellipse(xy=(objects['X_IMAGE'].loc[i]-1, objects['Y_IMAGE'].loc[i]-1),
                width=6*objects['A_IMAGE'].loc[i],
                height=6*objects['B_IMAGE'].loc[i],
                angle=objects['THETA_IMAGE'].loc[i] )
    e.set_facecolor('none')
    e.set_edgecolor('red')
    ax.add_artist(e)
    plt.scatter(objects['X_IMAGE'].loc[i]-1, objects['Y_IMAGE'].loc[i]-1, s=30, c='red', marker='o')
plt.title('Extracted results Objects: ' + str(len(objects)))
plt.tight_layout()
plt.savefig(work_path + 'extracted_'+filtro+'.png')
plt.show()

# Plot FWHM
fig, ax1 = plt.subplots(1,1, figsize=(5,5), sharey=False, sharex=True)
ax1.hist(60*60*objects['FWHM_WORLD'], label='FWHM ={:.3f}'.format(60*60*np.median(objects['FWHM_WORLD'])) + '$\pm$' + 
                                                                      '{:.3f}'.format(60*60*np.std(objects['FWHM_WORLD'])) + ' arcsec',
                                                                      bins=50)
ax1.legend()
fig.suptitle('FWHM '+filtro)
plt.tight_layout()
plt.savefig(work_path+'fwhm_'+filtro+'.png')
plt.show()

objects.to_csv(work_path+filtro+'.csv', index=False)
