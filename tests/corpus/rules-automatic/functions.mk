all: a a | b
	@echo "[$(words $+)] [$(firstword $^)] [$(notdir $<)] [$(value @)] [$(origin @)] [$(flavor @)]"
a b: ; @: