CC ?= gcc
CFLAGS ?= -O3 -Wall -Wextra -std=gnu11
.PHONY: all clean rank rank-reference
all: libsgprime.so
libsgprime.so: derived/cycle14_gmp.c modern/exact_gmp.c modern/dual_trace_gmp.c modern/elliptic_projective_gmp.c modern/sc11_sqrt_gmp.c derived/sc18_determination.c derived/sc19_determination.c
	$(CC) $(CFLAGS) -shared -fPIC $(filter %.c,$^) -o $@ -lgmp
libsgprime.so: derived/sc20_micro.inc
clean:
	rm -f libsgprime.so libscrank.so libscrankref.so

libsgprime.so: derived/sc21_gati.inc

libsgprime.so: derived/sc22_trikala.inc

libsgprime.so: derived/sc23_laya.inc

libsgprime.so: derived/sc24_samanvaya.inc

libsgprime.so: derived/sc25_ekikrta.inc

libsgprime.so: derived/sc26_bahu.inc

libsgprime.so: derived/sc27_samksepa.inc derived/sc27_prefix.inc

libsgprime.so: derived/sc28_mula.inc

libsgprime.so: derived/sc29_vyapaka.inc

libsgprime.so: derived/sc30_abheda.inc

libsgprime.so: modern/sc30_reference.inc

libsgprime.so: derived/sc31_sammiti.inc

libsgprime.so: derived/sc32_purna.inc

# SC32-R exact rank experiment (separate native library).
rank: libscrank.so
libscrank.so: derived/sc32_rank.c
	$(CC) $(CFLAGS) -shared -fPIC $< -o $@ -lm

# Independent modern counting reference (not linked to SC32-R).
rank-reference: libscrankref.so
libscrankref.so: modern/sc32_rank_reference.cpp
	$(CXX) -O3 -Wall -Wextra -std=c++17 -shared -fPIC $< -o $@

libscrank.so: derived/sc32_rank2.inc

libscrank.so: derived/sc32_rank2_v1.inc

libscrank.so: derived/sc32_rank2_v2.inc

libscrank.so: derived/sc32_rank2_v3.inc

libscrank.so: derived/sc32_rank2_v4.inc

libscrank.so: derived/sc32_rank2_v5.inc derived/sc32_rank2_v5_fit.inc

libscrank.so: derived/sc32_rank2_v6.inc

libscrank.so: derived/sc32_rank2_v7.inc

libscrank.so: derived/sc32_rank2_v8.inc

libscrank.so: derived/sc32_rank2_v9.inc

libscrank.so: derived/sc32_rank2_v10.inc

libscrank.so: derived/sc32_rank2_v11.inc derived/sc32_rank2_v11_wheels.inc

libscrank.so: derived/sc32_rank2_v12.inc

rank-v12-reference: libscrankv12ref.so
libscrankv12ref.so: modern/sc32_v12_reference.cpp modern/sc32_rank_reference.cpp
	$(CXX) -O3 -Wall -Wextra -std=c++17 -shared -fPIC $< -o $@

libscrank.so: derived/sc32_rank2_v13.inc

libscrank.so: derived/sc32_rank2_v14.inc

libscrank.so: derived/sc32_rank2_v15.inc

libscrank.so: derived/sc32_rank2_v16.inc
