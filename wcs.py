from astropy.io import fits
from astropy.wcs import WCS

# Load the WCS information from wcs.fits
wcs_file = './Observaciones/g3/wcs_b.fits'
wcs_header = fits.getheader(wcs_file)
wcs = WCS(wcs_header)

# Load the image FITS file and its data
image_file = './Observaciones/g3/b.FIT'
image_data, image_header = fits.getdata(image_file, header=True)

# Update the image header with WCS information
image_header.update(wcs.to_header())

# Save the updated FITS file with WCS info added
output_file = './Observaciones/g3/b_wcs.fits'
fits.writeto(output_file, image_data, header=image_header, overwrite=True)

print(f"WCS has been added and saved to {output_file}")