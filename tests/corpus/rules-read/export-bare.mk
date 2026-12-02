export
.X = 1
A-B = 2
1AB = 3
AB_1 = 4
all: ; @printenv .X || echo none; printenv A-B || echo none; printenv 1AB || echo none; printenv AB_1
