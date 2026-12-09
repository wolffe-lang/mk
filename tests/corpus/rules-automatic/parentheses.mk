out/a.o: src/x.c y.c src/x.c | build/dir build/dir y.c
	@printf "%s\n" "at=[$(@)] less=[$(<)] hat=[$(^)] newer=[$(?)] plus=[$(+)] order=[$(|)] star=[$(*)] percent=[$(%)]"
src/x.c y.c build/dir: ; @: