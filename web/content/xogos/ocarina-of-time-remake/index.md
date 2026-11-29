---
title: "The Legend of Zelda: Ocarina of Time (remake)"
date: 2026-11-28
subtitulo: "O remake de Ocarina of Time, en galego: textos, menús e o logotipo «A lenda de Zelda: Ocarina do tempo»."
sistema: "PC"
plataforma: "PC (Linux), co port de PC Longshot"
ano: 2026
compania: "Nintendo"
xenero: "Aventura"
version: "1.0"
estado: "Completa (textos)"

probada: true
probada_data: 2026-11-28
probada_texto: "Unha persoa xogou o xogo enteiro coa tradución posta, sen atopar textos rotos nin letras raras."

portada: "capturas/portada.png"
# capturas que saen tamén no escaparate da portada da web (teñen que amosar o galego)
escaparate:
  - "capturas/logo.png"
galeria:
  - imaxe: "capturas/logo.png"
    texto: "O logotipo en galego, «A lenda de Zelda: Ocarina do tempo», feito coas letras douradas do orixinal"
  - imaxe: "capturas/portada.png"
    texto: "Saria tocando a ocarina"

traducido:
  - "Todos os diálogos"
  - "Os menús, as opcións, os obxectos, os mapas e os consellos"
  - "O logotipo, «A lenda de Zelda: Ocarina do tempo», feito coas letras do orixinal"
# o título da lista (por defecto «Que queda en inglés»)
sen_traducir_titulo: "Que queda en castelán"
sen_traducir:
  - "As voces, que quedan en castelán, con subtítulos en galego"

rom:
  nome: "Longshot, probada coa versión 3.2.0"
  nota: "Este Ocarina of Time é [Longshot](https://git.magicbean.dev/MagicBeanDev/Longshot), o port de PC do remake de Switch 2, que se fai cos datos da túa propia copia do xogo. O paquete non trae nin o port nin o xogo: precisas telo xa funcionando en Linux. A tradución probouse coa versión 3.2.0 de Longshot; nas seguintes debería funcionar igual. Se atopas calquera erro, avísanos."

instalador:
  onde: "Linux"
  pasos:
    - "Descomprime o paquete onde queiras."
    - "Pecha o xogo."
    - "Fai dobre clic en `instalar.sh` (se pregunta que facer, escolle *Executar*). Ábrese unha xanela de terminal: busca Longshot el só e, se hai máis dunha copia, pregúntache en cal o pon; escribe o número e preme Intro. Se o tes noutro sitio, escolle «0» e indícalle a carpeta (a que ten `longshot_version.txt`, ou unha que a conteña)."
    - "Abre o xogo: xa está en galego."
    - "**Cada vez que actualices Longshot, volve executar `instalar.sh`**: a actualización devolve o castelán."
    - "Para volver ao castelán: dobre clic en `desinstalar.sh`."
  nota: "O galego ocupa o sitio do castelán de España: o instalador pon o código `es` no ficheiro `language.txt` do xogo. Para o logotipo fan falta `python3` e `zstd`, que traen case todas as distribucións; sen eles instálanse só os textos. Se o dobre clic abre o texto do ficheiro en vez de executalo (pasa en GNOME), fai clic dereito nel e escolle executalo como programa, ou abre unha terminal na carpeta e escribe `bash instalar.sh`."

descargas:
  - nome: "Ocarina of Time en galego"
    nota: "Versión 1.0 (.zip, 3,3 MB)"
    url: "https://github.com/enxebre-traducions/enxebre-traducions.github.io/releases/download/ocarina-of-time-remake-v1.0/Ocarina-of-Time-en-galego-1.0.zip"
    destacada: true

creditos:
  - ["Tradución", "Enxebre Traducións, con IA"]

agradecementos:
  - "A [Longshot](https://git.magicbean.dev/MagicBeanDev/Longshot), o port de PC de Team MagicBean, que permite xogar o remake en Linux."

video:
  youtube: "QJRZaVUoF-8"
---

O remake de *The Legend of Zelda: Ocarina of Time* volve contar a viaxe de Link desde o bosque Kokiri para salvar Hyrule de Ganondorf, agora co aspecto dun xogo de hoxe.

A tradución pon en galego todos os textos do xogo: diálogos, menús, obxectos, mapas e consellos, e tamén o logotipo, que pasa a ser *A lenda de Zelda: Ocarina do tempo*, coas mesmas letras douradas do orixinal. As voces quedan en castelán.

Unha persoa xogou o xogo enteiro, de principio a fin, coa tradución posta e sen atopar ningún problema.
