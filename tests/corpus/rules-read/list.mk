include list-a.mk list-b.mk
$(info main [$(MAKEFILE_LIST)])
all: ; @echo all
