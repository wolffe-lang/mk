X := 1
all: t$(X)
X := 2
t1: ; @echo one
t2: ; @echo two
