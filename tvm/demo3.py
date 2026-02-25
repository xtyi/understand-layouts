from tilelang import tvm

x = tvm.tir.Var("x", "int32")
y = tvm.tir.Var("y", "int32")
c = tvm.tir.SizeVar("c", "int32")
c0 = tvm.tir.SizeVar("c0", "int32")

def var_dom(iters):
    """Get domains of iterators"""
    return {var: tvm.ir.Range(0, ext) for var, ext in iters}


def ifuse(inputs, pred_extent=None):
    """Fuse iterators"""
    value, extent = 0, 1
    for i, ext in inputs:
        value = value * ext + i
        extent = extent * ext
    return value, extent if pred_extent is None else pred_extent


res = tvm.arith.detect_iter_map(
    [y * 3 + 1 + c + x],
    var_dom([(x, 3), (y, 4)]),
    predicate=True,
    check_level="bijective",
    simplify_trivial_iterators=True,
)
print(res.indices)
# [IterSum([IterSplit(IterMark(IterSum([IterSplit(IterMark(y, extent=4), lower_factor=1, extent=4, scale=3), IterSplit(IterMark(x, extent=3), lower_factor=1, extent=3, scale=1)], 0), extent=12), lower_factor=1, extent=12, scale=1)], 1 + c)]


res = tvm.arith.detect_iter_map(
    [ifuse([(x, 3), (y, 4)])[0]],
    var_dom([(x, 3), (y, 4)]),
    predicate=True,
    check_level="bijective",
    simplify_trivial_iterators=True,
)
print(res.indices)
# [IterSum([IterSplit(IterMark(IterSum([IterSplit(IterMark(x, extent=3), lower_factor=1, extent=3, scale=4), IterSplit(IterMark(y, extent=4), lower_factor=1, extent=4, scale=1)], 0), extent=12), lower_factor=1, extent=12, scale=1)], 0)]

res = tvm.arith.detect_iter_map(
    [(y + 1) * c + x],
    var_dom([(x, c), (y, 4)]),
    predicate=True,
    check_level="bijective",
    simplify_trivial_iterators=True,
)
print(res.indices)
# [IterSum([IterSplit(IterMark(IterSum([IterSplit(IterMark(y, extent=4), lower_factor=1, extent=4, scale=c), IterSplit(IterMark(x, extent=c), lower_factor=1, extent=c, scale=1)], 0), extent=c * 4), lower_factor=1, extent=c * 4, scale=1)], c)]

res = tvm.arith.detect_iter_map(
    [y * 3 + x, y],
    var_dom([(x, 3), (y, 4)]),
)
print(res.errors)
# Mapped indices are not independent.

res = tvm.arith.detect_iter_map(
    [y * 4 + x],
    var_dom([(x, 3), (y, 4)]),
)
print(res.errors)
# Could not normalize iterators

res = tvm.arith.detect_iter_map(
    [x * 4 + y * 2],
    var_dom([(x, 3), (y, 2)]),
    predicate=True,
    check_level="bijective",
    simplify_trivial_iterators=True,
)
print(res.indices)
# [IterSum([IterSplit(IterMark(IterSum([IterSplit(IterMark(x, extent=3), lower_factor=1, extent=3, scale=2), IterSplit(IterMark(y, extent=2), lower_factor=1, extent=2, scale=1)], 0), extent=6), lower_factor=1, extent=6, scale=2)], 0)]
