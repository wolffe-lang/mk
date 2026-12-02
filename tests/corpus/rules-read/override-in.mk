all:
	@echo first
include override-in1.mk
$(error after-include)
