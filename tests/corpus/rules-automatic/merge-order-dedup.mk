all: | a b a
all: | b c
	@echo "[$|] [$^] [$<]"
a b c: ; @: