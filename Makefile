.PHONY: check check-all examples build-example check-example check-go-rust check-http check-extended check-image
export EXAMPLE
CHECK = uv run --locked tools/check.py

check:
	$(CHECK)

check-all:
	$(MAKE) check
	$(MAKE) check-go-rust
	$(MAKE) check-http
	$(MAKE) check-extended

examples:
	$(CHECK) --list

build-example:
	$(CHECK) --example "$$EXAMPLE" --build-only

check-example:
	$(CHECK) --example "$$EXAMPLE"

check-go-rust:
	$(CHECK) --go-rust

check-http:
	$(CHECK) --http

check-extended:
	$(CHECK) --extended

check-image:
	bash tools/build-image.sh
