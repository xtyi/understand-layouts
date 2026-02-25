from tilelang import tvm

def var_dom(iters):
    """Get domains of iterators"""
    return {var: tvm.ir.Range(0, ext) for var, ext in iters}


x = tvm.tir.Var("x", "int32")
y = tvm.tir.Var("y", "int32")
z = tvm.tir.Var("z", "int32")
dom_map = var_dom([(x, 3), (y, 4), (z, 1)])
res = tvm.arith.detect_iter_map(
    [x, z],
    dom_map,
    predicate=True,
    check_level="bijective",
    simplify_trivial_iterators=True,
)
print(len(res.indices))
print(res.errors)
