/* Atividades Bororo — vocabulário único das atividades.
 * Objetos: só objetos Bororo atestados no Dicionário e na Enciclopédia Bororo da Plataforma Boe Eno Moto
 *   (plataformasindigenas/boeenomoto: data/dictionary.tsv; data/encyclopedia/boe-eke.md, boe-ekudawu.md,
 *   aga.md, akirio-ika.md). Ilustrações PROVISÓRIAS geradas por scripts/desenhar_objetos.py.
 * Animais: fauna_bororo (fauna.csv) e boeenomoto (data/fauna.yaml); fotos com autor e licença.
 * Áudios: gravações do dicionário Boe Eno Moto (data/audio), só para as palavras que têm gravação.
 * Grafia: alfabeto do dicionário (17 letras), sem acentos. Revisar com professores Boe.
 */
const ALFABETO = ["a","b","c","d","e","g","i","j","k","m","n","o","p","r","t","u","w"];
const VOGAIS = ["a","e","i","o","u"];
const CONSOANTES = ALFABETO.filter(l => !VOGAIS.includes(l));

const TEMAS = {
  objetos: { titulo: "Objetos", itens: [
  {
    "palavra": "baiga",
    "pt": "arco",
    "img": "img/objetos/baiga.svg",
    "audio": null
  },
  {
    "palavra": "tugo",
    "pt": "flecha",
    "img": "img/objetos/tugo.svg",
    "audio": null
  },
  {
    "palavra": "kodorabo",
    "pt": "cesto redondo",
    "img": "img/objetos/kodorabo.svg",
    "audio": null
  },
  {
    "palavra": "beto",
    "pt": "esteira",
    "img": "img/objetos/beto.svg",
    "audio": "audio/beto.webm"
  },
  {
    "palavra": "aria",
    "pt": "panela grande de barro",
    "img": "img/objetos/aria.svg",
    "audio": "audio/aria.webm"
  },
  {
    "palavra": "pori",
    "pt": "pote de barro",
    "img": "img/objetos/pori.svg",
    "audio": null
  },
  {
    "palavra": "kaibori",
    "pt": "mão de pilão",
    "img": "img/objetos/kaibori.svg",
    "audio": "audio/kaibori.webm"
  },
  {
    "palavra": "micira",
    "pt": "peneira",
    "img": "img/objetos/micira.svg",
    "audio": null
  },
  {
    "palavra": "puduga",
    "pt": "pente",
    "img": "img/objetos/puduga.svg",
    "audio": null
  },
  {
    "palavra": "buke",
    "pt": "rede de pescar",
    "img": "img/objetos/buke.svg",
    "audio": null
  },
  {
    "palavra": "baku",
    "pt": "bandeja trançada, abano",
    "img": "img/objetos/baku.svg",
    "audio": "audio/baku.webm"
  },
  {
    "palavra": "kuiara",
    "pt": "espátula de madeira",
    "img": "img/objetos/kuiara.svg",
    "audio": null
  }
] },
  animais: { titulo: "Animais", itens: [
  {
    "palavra": "adugo",
    "pt": "Onça pintada",
    "img": "img/animais/adugo.jpg",
    "credito": "© Charles J. Sharp, CC BY-SA 4.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Jaguar_(Panthera_onca_palustris)_female_Piquiri_River_2.JPG",
    "fauna_id": 1,
    "audio": null
  },
  {
    "palavra": "ki",
    "pt": "Anta",
    "img": "img/animais/ki.jpg",
    "credito": "© Bernard DUPONT from FRANCE, CC BY-SA 2.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Lowland_Tapir_(Tapirus_terrestris)_male_out_of_the_forest_..._-_Flickr_-_berniedup.jpg",
    "fauna_id": 10,
    "audio": null
  },
  {
    "palavra": "jui",
    "pt": "Caititu",
    "img": "img/animais/jui.jpg",
    "credito": "© Chrumps, CC BY-SA 3.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Tayassu_tajacu.jpg",
    "fauna_id": 13,
    "audio": null
  },
  {
    "palavra": "jugo",
    "pt": "Queixada",
    "img": "img/animais/jugo.jpg",
    "credito": "© Ana_Cotta, CC BY 2.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Tayassu_pecari_-Brazil-8.jpg",
    "fauna_id": 14,
    "audio": "audio/jugo.webm"
  },
  {
    "palavra": "akiwa",
    "pt": "Capivara",
    "img": "img/animais/akiwa.jpg",
    "credito": "© Clodomiro Esteves Junior, CC BY-SA 4.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Capivara(Hydrochoerus_hydrochaeris).jpg",
    "fauna_id": 29,
    "audio": null
  },
  {
    "palavra": "aka",
    "pt": "Gambá",
    "img": "img/animais/aka.jpg",
    "credito": "© Alex Popovkin, Bahia, Brazil, CC BY 2.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Didelphis_albiventris,_Bahia,_Brazil.jpg",
    "fauna_id": 25,
    "audio": null
  },
  {
    "palavra": "okwa",
    "pt": "Graxaim-do-mato",
    "img": "img/animais/okwa.jpg",
    "credito": "© Jan Ebr & Ivana Ebrová, CC BY 4.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Cerdocyon_thous_-_Jan_Ebr_and_Ivana_Ebrov%C3%A1_-_284951055.jpeg",
    "fauna_id": 7,
    "audio": null
  },
  {
    "palavra": "atubo",
    "pt": "Cariacu",
    "img": "img/animais/atubo.jpg",
    "credito": "© Raul654., CC BY-SA 3.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:White-tailed_deer_(Odocoileus_virginianus)_grazing_-_20050809.jpg",
    "fauna_id": 9,
    "audio": null
  },
  {
    "palavra": "iwe",
    "pt": "Ouriço",
    "img": "img/animais/iwe.jpg",
    "credito": "© Eric Kilby from Somerville, MA, USA, CC BY-SA 2.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Prehensile_Tail_Porcupine_Curled_and_Relaxed_(18144690005).jpg",
    "fauna_id": 27,
    "audio": null
  },
  {
    "palavra": "kudobo",
    "pt": "Quati",
    "img": "img/animais/kudobo.jpg",
    "credito": "© Liz Roy, CC BY-SA 3.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Coati.jpg",
    "fauna_id": 21,
    "audio": null
  },
  {
    "palavra": "buke",
    "pt": "Tamanduá-bandeira",
    "img": "img/animais/buke.jpg",
    "credito": "© Malene Thyssen, CC BY-SA 3.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Myresluger2.jpg",
    "fauna_id": 12,
    "audio": null
  },
  {
    "palavra": "enokuri",
    "pt": "Tatu-bola",
    "img": "img/animais/enokuri.jpg",
    "credito": "© Ltshears (derivative work: MAURILBERT), CC BY-SA 3.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Southern_Three_Banded_Armadillo_001-2.jpg",
    "fauna_id": 17,
    "audio": "audio/enokuri.webm"
  },
  {
    "palavra": "jerigigi",
    "pt": "Jabuti",
    "img": "img/animais/jerigigi.jpg",
    "credito": "© Mike Brady, CC BY 4.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Chelonoidis_carbonarius_386013561.jpg",
    "fauna_id": 18,
    "audio": null
  },
  {
    "palavra": "uwai",
    "pt": "Jacaré",
    "img": "img/animais/uwai.jpg",
    "credito": "© Lea Maimone, CC BY-SA 2.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Caiman_yacare.jpg",
    "fauna_id": 31,
    "audio": null
  },
  {
    "palavra": "pari",
    "pt": "Ema",
    "img": "img/animais/pari.jpg",
    "credito": "© Rufus46, CC BY-SA 3.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Nandu_Rhea_americana_Tierpark_Hellabrunn-1.jpg",
    "fauna_id": 92,
    "audio": null
  },
  {
    "palavra": "kudoro",
    "pt": "Arara-azul-grande",
    "img": "img/animais/kudoro.jpg",
    "credito": "© Leonardo Ramos, CC BY-SA 4.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Arara_Azul_no_Pantanal.jpg",
    "fauna_id": 56,
    "audio": null
  },
  {
    "palavra": "mea",
    "pt": "Cutía",
    "img": "img/animais/mea.jpg",
    "credito": "© Charles J. Sharp, CC BY-SA 4.0, via Wikimedia Commons",
    "fonte": "https://commons.wikimedia.org/wiki/File:Central_American_agouti_(Dasyprocta_punctata).jpg",
    "fauna_id": 38,
    "audio": null
  }
] }
};
