_NameEntryItems:
.db 12
  NameEntryText  6,  1,    "Introduce o teu nome"
  NameEntryText  3, 11, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
  NameEntryText  3, 13, "abcdefghijklmnopqrstuvwxyz"
  NameEntryText  3, 15, "áéíóúñ 0123456789  .,-!?‘’"
  NameEntryText  3, 17, "Atrás"
  NameEntryText 21, 17,                   "Seguinte"
  NameEntryText  3, 19, "Espazo"
  NameEntryText 23, 19,                     "Gardar"
  NameEntryText  1,  3, "┌─" ; Leave these ones alone...
  NameEntryText  1, 23, "╘═"
  NameEntryText 30,  3, "╖"
  NameEntryText 30, 23, "╝"

_NameEntryLookup:
.db 4
  NameEntryMask  3, 17, 5, "B" ; X, Y, length, type (Back)
  NameEntryMask 21, 17, 8, "N" ; Next
  NameEntryMask  3, 19, 6, "S" ; Space
  NameEntryMask 23, 19, 6, "V" ; saVe
.define NameEntryMinX 3
.define NameEntryMaxX 28
.define NameEntryMinY 11
.define NameEntryMaxY 19
