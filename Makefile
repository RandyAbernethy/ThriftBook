.PHONY: check check-all examples build-example check-example check-go-rust check-extended check-image
export EXAMPLE

check:
	python3 tools/check.py

check-all:
	$(MAKE) check
	$(MAKE) check-go-rust
	$(MAKE) check-extended

examples:
	python3 tools/check.py --list

build-example:
	python3 tools/check.py --example "$$EXAMPLE" --build-only

check-example:
	python3 tools/check.py --example "$$EXAMPLE"

check-go-rust:
	python3 tools/check.py --go-rust

check-extended:
	python3 tools/check.py --extended

check-image:
	bash tools/build-image.sh
