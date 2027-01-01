---
title: "Hades"
date: 2026-12-13
subtitulo: "Zagreo quere escapar do Inframundo, e agora discute co seu pai en galego."
sistema: "PC"
plataforma: "PC (Linux)"
ano: 2020
compania: "Supergiant Games"
xenero: "Acción roguelike"
version: "1.0"
estado: "Completa (textos)"

probada: true
probada_data: 2026-12-13
probada_texto: "Unha persoa xogouna coa tradución posta."

portada: "capturas/menu.png"
# capturas que saen tamén no escaparate da portada da web (teñen que amosar o galego)
escaparate:
  - "capturas/zagreo.png"
  - "capturas/caronte-tenda.png"
galeria:
  - imaxe: "capturas/menu.png"
    texto: "O menú principal"
  - imaxe: "capturas/zagreo.png"
    texto: "Zagreo atópase con Caronte e a súa tenda"
  - imaxe: "capturas/caronte-tenda.png"
    texto: "O Pozo de Caronte: obxectos, efectos e axudas"
  - imaxe: "capturas/megera.png"
    texto: "Megera, a primeira das Furias"
  - imaxe: "capturas/hades.png"
    texto: "Hades, o deus dos mortos, no seu despacho"
  - imaxe: "capturas/casa.png"
    texto: "Os subtítulos do que se di na Casa de Hades"

traducido:
  - "Todos os diálogos, cos nomes e títulos dos personaxes"
  - "Os subtítulos do que se di mentres xogas"
  - "Os menús, as opcións, as axudas e a tenda de Caronte"
  - "As bendicións dos deuses, as armas, os obxectos, os inimigos e o Códice enteiro"
sen_traducir:
  - "As voces seguen en inglés (con subtítulos en galego)"
  - "Quedan algúns restos en inglés"

rom:
  nome: "Hades de Steam, Epic ou Game Pass"
  nota: "En Linux, co xogo de Windows funcionando con Proton. O galego ponse no sitio do alemán: no xogo, en Opcións → Idioma, «Deutsch» pasa a chamarse «Galego». O paquete non trae o xogo: precisas telo instalado."

instalador:
  onde: "Linux"
  pasos:
    - "Descomprime o paquete onde queiras."
    - "Pecha o xogo."
    - "Fai dobre clic en `instalar.sh` (se pregunta que facer, escolle *Executar*). Ábrese unha xanela de terminal onde só tes que ir respondendo: busca o xogo el só (Steam, Heroic, Lutris, Bottles, Wine, ~/Games…) e pregúntache en cal das copias o pon; escribe o número e preme Intro. Se o tes noutro sitio, escolle «0» e indícalle a carpeta do xogo."
    - "Abre o xogo e escolle «Galego» en Opcións → Idioma."
    - "Para deixalo como estaba: dobre clic en `desinstalar.sh`."
  nota: "Precisa python3, que vén en case todas as distribucións. O instalador garda os ficheiros orixinais ao lado (`.orixinal`) e o desinstalador volve poñelos. Mentres estea instalado, o alemán non se pode escoller. Se o xogo se actualiza ou comproba os seus ficheiros, volve o alemán: abonda con executar outra vez `instalar.sh`. Se o dobre clic abre o texto do ficheiro en vez de executalo (pasa en GNOME), fai clic dereito nel e escolle executalo como programa, ou abre unha terminal na carpeta e escribe `bash instalar.sh`."

descargas:
  - nome: "Hades en galego"
    nota: "Versión 1.0 (.zip, 0,7 MB)"
    url: "https://github.com/enxebre-traducions/enxebre-traducions.github.io/releases/download/hades-v1.0/Hades-en-galego-1.0.zip"
    destacada: true

creditos:
  - ["Tradución", "Enxebre Traducións, con IA"]

# Atopouno ferramentas/videos_youtube.py
video:
  youtube: "umxg8G2IU68"
---

*Hades* é un roguelike de acción de Supergiant Games: es Zagreo, o fillo de Hades, e queres fuxir do Inframundo. Cada intento é unha carreira por salas cheas de inimigos, coa axuda das bendicións dos deuses do Olimpo; cando morres, volves á Casa de Hades, falas con todo o mundo e volves probar. A historia avanza a cada intento, e a maior parte do xogo son conversas.

A tradución pon en galego todo o texto: os diálogos (máis de vinte mil frases), os subtítulos do que se di mentres xogas, os menús, as bendicións, as armas e o Códice. As voces seguen en inglés. Se atopas algunha frase rara, avísanos.
