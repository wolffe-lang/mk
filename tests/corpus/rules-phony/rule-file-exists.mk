$(shell touch out; touch -t 202001010000 force)
.PHONY: force
out: force
	@echo remade "[$?]"
force: ;
