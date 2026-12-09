all: one two
	@echo all
one: ; @echo "[$@] [$<] [$+] [$|] [$*]"
two: ; @echo "[$@] [$<] [$+] [$|] [$*]"