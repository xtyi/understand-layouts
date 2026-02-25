from tilelang import tvm
from tilelang import language as T
from tvm.arith import detect_iter_map

i = T.dynamic("i", "int32")
prim_expr = i * 4

def var_dom(iters):
    """Get domains of iterators"""
    return {var: tvm.ir.Range(0, ext) for var, ext in iters}

res = detect_iter_map([prim_expr], var_dom([(i, 128)]))
print(res.indices)
