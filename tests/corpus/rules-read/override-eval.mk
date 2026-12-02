all:
	@echo first
$(eval all: ; @echo second)
$(error after-eval)
