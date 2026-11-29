CC ?= gcc
ORIGINAL := historical/original/siddhanta-ganita
.PHONY: build reference test verify-example clean
build:
	$(MAKE) -C $(ORIGINAL)/native rank
	mkdir -p build
	$(CC) -O3 -std=gnu11 -shared -fPIC core/native/level_bridge.c -o build/liblevels.so -lm
reference:
	$(MAKE) -C $(ORIGINAL)/native rank-reference rank-v12-reference
test: build reference
	python -m unittest discover -s tests -v
verify-example: reference
	python -m references.verify_rank 123456789 2543568463
clean:
	rm -rf build
	$(MAKE) -C $(ORIGINAL)/native clean
