.hidden: ; @echo hidden
.x y: ; @echo $@
.d/z: ; @echo $@
$(info [$(.DEFAULT_GOAL)] [$(origin .DEFAULT_GOAL)] [$(flavor .DEFAULT_GOAL)])
