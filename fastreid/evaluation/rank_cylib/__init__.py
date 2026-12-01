# encoding: utf-8
"""
@author:  liaoxingyu
@contact: sherlockliao01@gmail.com
"""


def compile_helper():
    """Compile helper function at runtime. Make sure this
    is invoked on a single process."""
    import os
    import subprocess

    path = os.path.abspath(os.path.dirname(__file__))
    import sys as _sys
    # build with the interpreter that is running fastreid (not whatever `python3` is on PATH)
    ret = subprocess.run(["make", "-C", path, "PYTHON=" + _sys.executable])
    if ret.returncode != 0:
        print("Making cython reid evaluation module failed, exiting.")
        import sys

        sys.exit(1)
