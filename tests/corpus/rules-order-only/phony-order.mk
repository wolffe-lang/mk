$(shell touch out)
.PHONY: order
out: | order
	@echo WRONG
order: ; @echo order