---
title: "Phantasy Star"
date: 2026-12-06
subtitulo: "O gran RPG da Master System, en galego sobre a retradución de SMS Power!"
sistema: "Master System"
plataforma: "Master System"
ano: 1987
compania: "SEGA"
xenero: "Rol"
version: "0.9"
estado: "Completa"

probada: false
sen_probar: "Está traducida enteira e xogouse o comezo en Mesen: pantalla de título, introdución, menús e opcións. Aínda ninguén a xogou de principio a fin."

portada: "capturas/titulo-gl.png"
pixelada: true
# capturas que saen tamén no escaparate da portada da web (teñen que amosar o galego)
escaparate:
  - "capturas/nero-tylon.png"
lingua_orixinal: "xaponés"
comparacions:
  - nome: "Título"
    orixinal: "capturas/titulo-xp.png"
    galego: "capturas/titulo-gl.png"
  - nome: "Camineet"
    orixinal: "capturas/intro-xp.png"
    galego: "capturas/intro-gl.png"
  - nome: "Nero"
    orixinal: "capturas/nero-xp.png"
    galego: "capturas/nero-gl.png"
  - nome: "A cidade"
    orixinal: "capturas/vila-xp.png"
    galego: "capturas/vila-gl.png"
  - nome: "O menú"
    orixinal: "capturas/menu-xp.png"
    galego: "capturas/menu-gl.png"
comparacions_nota: "Arrastra a liña para comparar co orixinal xaponés de 1987. Capturas sacadas do emulador co parche aplicado."
galeria:
  - imaxe: "capturas/nero-tylon.png"
    texto: "As últimas palabras de Nero: busca a Tylon e derrota a Lashiec"
  - imaxe: "capturas/alisa.png"
    texto: "Alisa xura vingar o seu irmán"
  - imaxe: "capturas/opcions.png"
    texto: "As opcións que engadiu a retradución, tamén en galego"

traducido:
  - "Os 470 textos do xogo: diálogos, tendas, igrexas, mensaxes de combate, a introdución e o final"
  - "Os nomes de todos os obxectos, armas, armaduras, vehículos e monstros, co seu artigo en galego (un/unha/o/a/os, dun/dunha/do/da/dos)"
  - "Menús, feitizos, opcións, proba de son, pantalla do nome e créditos"
  - "A pantalla de título e os letreiros da cidade («TENDA» e «SAÍDA»)"

rom:
  nome: "Phantasy Star (Japan).sms"
  nota: "A versión xaponesa orixinal, a mesma que usa a retradución de SMS Power!. **Non valen** a versión USA/Europa, a brasileira nin as de Virtual Console ou Sega Ages."
  crc32: "6605D36A"
  md5: "dfebc48dfe8165202b7f002d8bac477b"
  tamano: "524 288 bytes"

parcheador:
  parche: "parches/phantasy-star-sms/phantasy_star_galego.ips"
  extension: ".sms"
  # A Master System non leva cabeceira: o SHA-1 é o da ROM enteira
  sha1_entrada: "c9a40ddd217c58dddcd6b5c0fe66c3a50d3e68e4"
  sha1_saida: "a9024230219804323432a0305c856686641ce843"
  tamano_sen_cabeceira: 524288
  cabeceira: ""
  saida: "Phantasy Star (galego).sms"

descargas:
  - nome: "Parche BPS"
    nota: "Recomendado se parcheas á man: avisa se a ROM non é a boa"
    ficheiro: "parches/phantasy-star-sms/phantasy_star_galego.bps"
    destacada: true
  - nome: "Parche IPS"
    nota: "Para aplicadores antigos. Non comproba nada"
    ficheiro: "parches/phantasy-star-sms/phantasy_star_galego.ips"
  - nome: "Paquete completo"
    nota: "Os dous parches, o LEME e a fonte para recompilala (.zip)"
    url: "https://github.com/enxebre-traducions/enxebre-traducions.github.io/releases/download/phantasy-star-sms-v0.9/Phantasy-Star-galego-v0.9.zip"

creditos:
  - ["Tradución", "Enxebre Traducións, con IA"]
  - ["Baseada en", "A [Phantasy Star Retranslation](https://www.smspower.org/Translations/PhantasyStar-SMS-EN) de SMS Power! (Maxim, Paul Jensen, Z80 Gaiden, Satsu, Popfan, kusfo e o resto do equipo): o motor, as fontes, as melloras e a retradución desde o xaponés"]
---

O sistema solar de Algol vive baixo o mando de Lashiec. Cando os seus soldados matan o seu irmán Nero, Alisa decide acabar co tirano: percorrerá os tres planetas, Palma, Motavia e Dezoris, xunto a Myau, un animal que fala, o guerreiro Tylon e o esper Lutz. SEGA publicouno en 1987 para a Master System, con masmorras en tres dimensións e unha protagonista feminina cando case ninguén as tiña.

Esta tradución está feita sobre a **retradución de SMS Power!**, que volveu traducir o xogo desde o xaponés orixinal e lle engadiu moitas melloras: fiestras máis grandes, nomes enteiros, fontes novas, opcións de velocidade e de experiencia, e un motor que pon soa o artigo correcto diante de cada obxecto e de cada monstro. Nós só puxemos o galego enriba dese traballo, e por iso a pantalla de título di «Baseada na retradución 2.7 de SMS Power!».

Ese proxecto só acepta traducións feitas por persoas que falen a lingua, sen traducións xeradas por IA sen revisar. Esta fíxose con IA, así que **non forma parte da súa retradución oficial nin está avalada por eles**: calquera fallo é noso. Como pide a súa licenza, a fonte desta versión (os textos, os menús, as imaxes e os cambios no seu código) vai no paquete completo e no [noso repositorio](https://github.com/enxebre-traducions/enxebre-traducions.github.io/tree/main/phantasy-star-sms/fonte), coas mesmas condicións ca o orixinal.

Probouse o comezo en Mesen. Falta que alguén a xogue de principio a fin: se o fas, avísanos.
