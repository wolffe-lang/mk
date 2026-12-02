all: $(eval X := from-eval) dep
	@echo [$(X)]
$(info read [$(X)])
dep: ; @echo dep
