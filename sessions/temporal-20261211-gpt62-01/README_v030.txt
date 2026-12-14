SPH v0.30 — finite 3D escape certificates (regenerated after container reset).
Run: python escape3d_v030.py to reconstruct numerical candidates and integer certificates.
The saved integer witnesses can be checked with escape3d_v030.check as follows:
import numpy as np
from fractions import Fraction
from escape3d_v030 import check
for M in (1,2,3):
    z=np.load(f'escape_fixture_{M}.npz')
    print(check(M,z['Q'],z['trial'],z['escape_ids'],z['witness'],int(z['scale']),Fraction(int(z['target_num']),int(z['target_den']))))
No eigensolver or floating inverse is required for saved-witness checks. These are exact finite, frozen-link candidate-model escape-energy certificates; no physical promotion or infinite-volume binding claim. This bundle contains only the regenerated 3D evidence, not the original chain trial logs.
