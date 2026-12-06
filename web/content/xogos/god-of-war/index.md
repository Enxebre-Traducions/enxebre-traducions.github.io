---
title: "God of War"
date: 2026-12-06
subtitulo: "Kratos contra os deuses do Olimpo, agora en galego e con voces."
sistema: "PS2"
plataforma: "PlayStation 2"
ano: 2005
compania: "Santa Monica Studio"
xenero: "Acción e aventura"
version: "0.4"
estado: "Completa, con dobraxe"

probada: false
sen_probar: "Probouse só o comezo, na consola e no emulador: os menús, a introdución e a primeira parte do barco. Aínda non se probou ata o final."

portada: "capturas/titulo.png"
# capturas que saen tamén no escaparate da portada da web (teñen que amosar o galego)
escaparate:
  - "capturas/rotulo.png"
  - "capturas/info-melloras.png"
galeria:
  - imaxe: "capturas/titulo.png"
    texto: "O menú do título"
  - imaxe: "capturas/dificultade.png"
    texto: "A escolla de dificultade"
  - imaxe: "capturas/rotulo.png"
    texto: "O rótulo da introdución, tamén en galego"
  - imaxe: "capturas/barco.png"
    texto: "Kratos no barco, ao comezo da aventura"
  - imaxe: "capturas/info-melloras.png"
    texto: "Os avisos e os titoriais"
  - imaxe: "capturas/melloras.png"
    texto: "As melloras das Follas do Caos"

traducido:
  - "As voces: unha dobraxe completa feita con IA, cunha voz galega para cada personaxe (Kratos, a narradora, Atenea, Ares, Zeus, Poseidón…), no xogo e nos vídeos"
  - "As mensaxes, os titoriais, os menús, as melloras e a pantalla de morte"
  - "O rótulo do comezo: «Tres semanas antes / Mar Exeo»"
sen_traducir:
  - "Os vídeos extra do menú de bonificacións"
  - "Algúns berros e coros, que quedan cos orixinais"

rom:
  nome: "God of War (USA), SCUS-97399, en imaxe .iso"
  nota: "A versión americana, de 60 Hz. O paquete non trae nada do xogo."
  crc32: "587635E4"
  md5: "7dd68e0f5964abcf8282fc4e1ad41400"
  tamano: "8 522 792 960 bytes"

descargas:
  - nome: "PlayStation 2, con dobraxe"
    nota: "Versión 0.4 (.zip, 804 MB). Parche xdelta: textos e voces"
    url: "https://github.com/enxebre-traducions/enxebre-traducions.github.io/releases/download/god-of-war-v0.4/God-of-War-en-galego-PS2-0.4.zip"
    destacada: true

creditos:
  - ["Tradución", "Enxebre Traducións, con IA"]
  - ["Dobraxe", "Voces xeradas con IA"]
---

*God of War* é o xogo de acción que presentou a Kratos, un guerreiro espartano ao servizo dos deuses do Olimpo que busca vinganza contra Ares, o deus da guerra.

O xogo non ten subtítulos: a historia vai toda en voz. Por iso esta tradución é sobre todo unha dobraxe: cada personaxe fala coa súa propia voz galega, feita con IA, tanto no xogo coma nos vídeos. Tamén están en galego os menús, os titoriais, as mensaxes e o rótulo da introdución.

### Como se parchea

O paquete leva o ficheiro `God-of-War-galego.xdelta` e un LEME coas instrucións. Aplica o parche á túa imaxe `God of War (USA).iso` con `xdelta3` (na terminal: `xdelta3 -d -s "God of War (USA).iso" God-of-War-galego.xdelta "God of War (galego).iso"`) ou con Delta Patcher. Os parcheadores do navegador non serven: a imaxe é demasiado grande para eles.

A imaxe en galego funciona en emuladores, como PCSX2, e na consola con calquera sistema que lea imaxes .iso (OPL, MX4SIO…). Mide máis de 4 GB: na tarxeta ou no USB, usa exFAT ou NTFS, non FAT32.
