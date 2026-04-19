import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

work_path = './Observaciones/g3/'
#U = pd.read_csv('U.csv')
B = pd.read_csv(work_path+'b.csv')
V = pd.read_csv(work_path+'v.csv')
R = pd.read_csv(work_path+'r.csv')

def set_index(filtro):
    filtro['ra'] = round(filtro.X_WORLD,3)
    filtro['dec'] = round(filtro.Y_WORLD,3)
    filtro = filtro.drop_duplicates(subset=['ra', 'dec'])
    index = pd.MultiIndex.from_tuples(zip(filtro.ra, filtro.dec), names=["ra", "dec"])
    filtro.index=index
    return filtro

HR = pd.DataFrame()

R = set_index(R)

V = set_index(V)
B = set_index(B)


HR['R'] = R.FLUX_BEST
HR['Rmag'] = R.MAG_BEST
HR['B'] = B.FLUX_BEST
HR['Bmag'] = B.MAG_BEST
HR['V'] = V.FLUX_BEST
HR['Vmag'] = V.MAG_BEST

HR['B-V'] = -2.5*np.log10(HR['B']/HR['V'])
HR['B-R'] = -2.5*np.log10(HR['B']/HR['R'])

HR['B-V_froms'] = HR['Bmag'] - HR['Vmag']

HR['Vmag_cal'] = -2.5*np.log10(HR['V']/HR['V'].array.median())
HR['Rmag_cal'] = -2.5*np.log10(HR['R']/HR['R'].array.median())

plt.plot(HR['Bmag'] - HR['Vmag'], HR['Bmag'] , 'o', markersize=5)
plt.gca().invert_yaxis()
#plt.gca().invert_xaxis()
plt.xlabel('B-V')
plt.ylabel('B Magnitude')
plt.title('47 Tuc - '+str(len((HR['Bmag'] - HR['Vmag']).dropna())) + ' sources')
plt.savefig(work_path+'HR_DIAGRAM_BV.png')
plt.show()

plt.plot(HR['Vmag'] - HR['Rmag'], HR['Vmag'] , 'o', markersize=5)
plt.gca().invert_yaxis()
#plt.gca().invert_xaxis()
plt.xlabel('R-V')
plt.ylabel('V Magnitude')
plt.title('47 Tuc - '+str(len((HR['Vmag'] - HR['Rmag']).dropna())) + ' sources')
plt.savefig(work_path+'HR_DIAGRAM_RV.png')
plt.show()

HR.to_csv(work_path+'HRg1.csv')
