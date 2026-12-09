all: a b a | a b c c
	@echo "[$^] [$+] [$?] [$<] [$|]"
a b c: ; @: