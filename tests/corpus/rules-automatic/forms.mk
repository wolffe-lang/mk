out/a.o: src/x.c y.c src/x.c | build/dir
	@echo "@D=[$(@D)] @F=[$(@F)]"
	@echo "<D=[$(<D)] <F=[$(<F)]"
	@echo "^D=[$(^D)] ^F=[$(^F)]"
	@echo "?D=[$(?D)] ?F=[$(?F)]"
	@echo "+D=[$(+D)] +F=[$(+F)]"
	@echo "*D=[$(*D)] *F=[$(*F)]"
	@echo "%D=[$(%D)] %F=[$(%F)]"
src/x.c y.c build/dir: ; @: