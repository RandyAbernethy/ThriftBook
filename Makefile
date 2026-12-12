.PHONY: check check-image

check:
	python3 tools/check.py

check-image:
	bash tools/build-image.sh
