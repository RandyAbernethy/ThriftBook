.PHONY: check check-go-rust check-image

check:
	python3 tools/check.py

check-go-rust:
	python3 tools/check.py --go-rust

check-image:
	bash tools/build-image.sh
