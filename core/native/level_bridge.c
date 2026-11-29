/* Additive adapter around byte-preserved original SC32 native code.
 * No change to original mathematics and no reference linkage. */
#include "../../historical/original/siddhanta-ganita/native/derived/sc32_rank.c"

uint64_t gmlra_l1_coordinate(uint64_t n) {
    if (n < 1 || n > UINT64_C(4118054813)) return 0;
    if (n == 1) return 2;
    uint64_t x = n >= 32 ? estimatev5(n) : n * (3 * (64 - __builtin_clzll(n)) + 2) / 4;
    return x < 3 ? 3 : x;
}

/* 1 exact, 2 unresolved (repair outside budget), 0 execution failure. */
int gmlra_l2_single(void *handle, uint64_t n, uint64_t *out, v16_stats *stats) {
    wheel9 vw;
    v16_stats s = {0};
    v2_chart a = {0};
    a.compact = 1;
    uint64_t terms[4] = {0}, rev[6] = {0};
    if (!handle || !out || n < 1 || n > UINT64_C(4118054813) || !initwheel9(&vw, handle, 5)) return 0;
    v12_stats *v = &s.base.base;
    v9_stats *z = &v->base;
    z->base.wheel_bytes = sc32_rank2_v8_wheel_bytes(handle);
    z->virtual_rows = 1;
    int status = 0;
    if (n == 1) { *out = 2; status = 1; goto done; }
    uint64_t x = gmlra_l1_coordinate(n), c;
    z->base.base.base.base.initial_x = x;
    if (!countv16(x, &vw, &a, &c, z, 1|4|32, terms, rev)) goto done;
    z->base.base.base.base.initial_count = c;
    if (repairv2(x, c, n, &a, out, &z->base.base.base.base.base.base.base, budgetv2(x,1),1)) {
        status = 1; z->base.base.base.base.one_chart = 1; v->discarded_anchor = 1;
    } else status = 2;
 done:
    releasev2(&a);
    s.base.symmetric_terms = terms[0]; s.base.boundary_groups = terms[1];
    s.base.diagonal_terms = terms[2]; s.base.retired_coordinates = terms[3];
    s.roots = rev[0]; s.dependencies = rev[1]; s.omitted_seeds = rev[2];
    s.dependency_scans = rev[3]; s.basis_marks = rev[4]; s.early_rows = rev[5];
    if (stats) *stats = s;
    return status;
}
