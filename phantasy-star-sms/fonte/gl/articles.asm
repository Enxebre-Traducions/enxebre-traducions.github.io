      ld de,ArticlesLower
      cp $01      ; article = un, unha, o, a, os
      jp z,_Start_Art

      ld de,ArticlesInitialUpper
      cp $02      ; article = Un, Unha, O, A, Os
      jp z,_Start_Art

      ld de,ArticlesPossessive
      cp $03      ; article = dun, dunha, do, da, dos
      jp z,_Start_Art

      ; article = a un, a unha, ao, á, aos
      ld de,ArticlesDirective
      jp _Start_Art

; Galego. Order is:
; - Masculine single indefinite
; - Feminine single indefinite
; - Masculine single definite
; - Feminine single definite
; - Masculine plural definite
ArticlesLower:        .dw _un,    _unha,     _o,   _a,     _os
ArticlesInitialUpper: .dw _Un,    _Unha,     _O,   _A,     _Os
ArticlesPossessive:   .dw _dun,   _dunha,    _do,  _da,    _dos
ArticlesDirective:    .dw _a_un,  _a_unha,   _ao,  _a_f,   _aos
; (stored reversed, with the trailing space first)
_un:      Article " nu"
_unha:    Article " ahnu"
_o:       Article " o"
_a:       Article " a"
_os:      Article " so"
_Un:      Article " nU"
_Unha:    Article " ahnU"
_O:       Article " O"
_A:       Article " A"
_Os:      Article " sO"
_dun:     Article " nud"
_dunha:   Article " ahnud"
_do:      Article " od"
_da:      Article " ad"
_dos:     Article " sod"
_a_un:    Article " nu a"
_a_unha:  Article " ahnu a"
_ao:      Article " oa"
_a_f:     Article " á"
_aos:     Article " soa"
