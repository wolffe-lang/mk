all:
	@printf '[%s] [%s] [%s]\n' '$(MAKE)' '$(origin MAKE)' '$(flavor MAKE)'
	@$(MAKE) -s -f sub.mk
