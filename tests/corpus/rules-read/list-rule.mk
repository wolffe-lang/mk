all: $(lastword $(MAKEFILE_LIST)) inc
	@echo [$^]
include list-rule-inc.mk
