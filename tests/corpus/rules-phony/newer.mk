$(shell touch out)
.PHONY: force
out: force
	@echo remade "[$?]"