# Como compilar a tradución galega de Phantasy Star

Parte da Phantasy Star Retranslation de SMS Power! (https://github.com/maxim-zhao/psrp),
commit `a16d6474c771f606c6a5dc5c580b94cedb6dca35` (2.7 beta, 14-nov-2026).

1. Clona o repositorio orixinal nese commit e copia aquí dentro:
   - `gl/` → `psrp/gl/` (todo o específico do galego: guión, menús, listas, artigos, fontes,
     pantalla de título e letreiros da cidade).
   - Aplica `psrp-galego.patch` (`git apply psrp-galego.patch`): engade `WORD_COUNT_gl` ao makefile e as
     etiquetas galegas `<do>`, `<ao>` e `<el/ela>` a `tools.py`.
2. Pon a ROM xaponesa como `psrp/PS1-J.SMS` (CRC32 6605D36A).
3. `cd psrp && make ps1jert.gl.sms` (e `ps1jert.gl.ips` / `ps1jert.gl.bps` para os parches).

Ferramentas: as do proxecto orixinal (WLA DX, Flips, BMP2Tile, Python 3). En Linux compiláronse WLA DX e
Flips desde o seu código; BMP2Tile é de Windows, e aquí vai `bmp2tile.py`, unha copia en Python do que usa o
makefile, que xera exactamente os mesmos gráficos (os 101 da versión 2.6.1 saen idénticos byte a byte), cos
compresores orixinais de https://github.com/maxim-zhao/bmp2tilecompressors compilados como bibliotecas
(`libgfxcomp_phantasystar.so` e `libgfxcomp_phantasystargaiden.so` nun cartafol `lib/` ao seu lado).
Coa versión actual de WLA DX hai que engadir `-MG` despois de `-M` (o makefile usa `-M -t`).

Exemplo en Linux:

    make WLAZ80=wla-z80-con-MG WLALINK=wlalink FLIPS=flips BMP2TILE=bmp2tile.py PY=python3 ps1jert.gl.sms

`script-traducion.json` e `glosario.md` son os textos de traballo (inglés, castelán, portugués e galego de
cada frase); o que entra no xogo é `gl/script.yaml`.

Licenza: a mesma que o proxecto orixinal, sen restricións. Úsao como queiras.
