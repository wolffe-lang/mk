.EXPORT_ALL_VARIABLES:
.Y = 1
Z = 2
all: ; @printenv .Y || echo none; printenv Z
