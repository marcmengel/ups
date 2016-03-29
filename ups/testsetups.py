
import sys
sys.path.insert(0,"/grid/fermiapp/products/common/etc")
import setups
import os
 
ups = setups.setups()
ups.use_python("v2_6_2")
ups.setup("fife_utils")
print "FIFE_UTILS_DIR is ", os.environ["FIFE_UTILS_DIR"]
print "PYTHON_DIR is ", os.environ["PYTHON_DIR"]
print ups.ups("list","upd")
