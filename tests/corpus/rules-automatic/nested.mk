REF = [$@] [$+] [$|] [$*]
all: a a | b
	@echo "$(REF)"
a b: ; @: