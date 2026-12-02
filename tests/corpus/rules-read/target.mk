N := a
$(N): ; @echo made-$@
N := b
b: ; @echo made-b
