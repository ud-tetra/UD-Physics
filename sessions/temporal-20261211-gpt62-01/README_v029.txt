SPH v0.29 reproducibility package — Physical Promotion = 0
Unzip, open a shell at the package root and set SPH028_DIR to the absolute path of its sph028 folder.
Python 3 + NumPy, SciPy, SymPy; set OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1.
Run python sph029/cert_v029.py (reads the included exact rational fixture), python sph029/replay_v029.py, and python sph029/scaling_v029.py.
The certificate relies on the explicitly bounded conventional binary64 arithmetic model, not interval Newton. BLAS/LAPACK implementations must satisfy the stated scalar/dot-product error assumptions. Results of numerical optimizer/eigenpairs may vary with libraries; the exact fixture is fixed.
SHA256SUMS lists package files (excluding SHA256SUMS itself). Bulk arrays/raw data are supplied here, not all in the GitHub session capture.
