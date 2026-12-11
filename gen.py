# -*- coding: utf-8 -*-
"""Gera public/index.html do Varanda Gospel (leve, sem MP3, voz do aparelho)."""
import json, html

VERSES = [
 ("Salmos 23:1", "O Senhor é o meu pastor, nada me faltará.", "Deus cuida de nós como um pastor cuida das suas ovelhas: nada falta a quem confia nele."),
 ("Salmos 91:1", "Aquele que habita no esconderijo do Altíssimo, à sombra do Onipotente descansará.", "Quem mora perto de Deus vive guardado por Ele, em paz e segurança."),
 ("João 3:16", "Porque Deus amou o mundo de tal maneira que deu o seu Filho unigênito, para que todo aquele que nele crê não pereça, mas tenha a vida eterna.", "O amor de Deus é tão grande que Ele deu Jesus por nós, para termos vida eterna."),
 ("Filipenses 4:13", "Posso todas as coisas naquele que me fortalece.", "Com Cristo, temos força para enfrentar qualquer situação."),
 ("Jeremias 29:11", "Porque eu bem sei os pensamentos que penso de vós, diz o Senhor; pensamentos de paz, e não de mal, para vos dar o fim que esperais.", "Deus tem planos de paz e de esperança para a nossa vida."),
 ("Provérbios 3:5", "Confia no Senhor de todo o teu coração, e não te estribes no teu próprio entendimento.", "Confie em Deus de todo o coração, mesmo quando não entender o caminho."),
 ("Isaías 41:10", "Não temas, porque eu sou contigo; não te assombres, porque eu sou teu Deus; eu te fortaleço, e te ajudo, e te sustento com a destra da minha justiça.", "Deus está conosco, nos fortalece e nos sustenta com a sua mão."),
 ("Mateus 11:28", "Vinde a mim, todos os que estais cansados e oprimidos, e eu vos aliviarei.", "Jesus chama quem está cansado e promete descanso."),
 ("Salmos 46:1", "Deus é o nosso refúgio e fortaleza, socorro bem presente na angústia.", "Em qualquer angústia, Deus é o nosso refúgio seguro."),
 ("Romanos 8:28", "E sabemos que todas as coisas contribuem juntamente para o bem daqueles que amam a Deus.", "Deus usa todas as coisas para o bem de quem o ama."),
 ("João 14:27", "Deixo-vos a paz, a minha paz vos dou; não vo-la dou como o mundo a dá. Não se turbe o vosso coração, nem se espante.", "A paz de Jesus é diferente da paz do mundo: ela acalma o coração."),
 ("Salmos 119:105", "Lâmpada para os meus pés é tua palavra, e luz para o meu caminho.", "A Palavra de Deus ilumina cada passo do nosso caminho."),
 ("Tiago 1:5", "E, se algum de vós tem falta de sabedoria, peça-a a Deus, que a todos dá liberalmente, e o não lança em rosto, e ser-lhe-á dada.", "Quem precisa de sabedoria pode pedir a Deus, que dá com generosidade."),
 ("Salmos 37:4", "Deleita-te também no Senhor, e ele te concederá o que deseja o teu coração.", "Quando a nossa alegria está em Deus, Ele cuida dos desejos do nosso coração."),
 ("1 Coríntios 13:4", "O amor é sofredor, é benigno; o amor não é invejoso; o amor não trata com leviandade, não se ensoberbece.", "O amor verdadeiro é paciente, bondoso e humilde."),
]

PLACES = [
 ("Ur dos Caldeus", "Gênesis 11:31", "Terra de Abraão, de onde Deus o chamou para uma nova terra."),
 ("Harã", "Gênesis 12:4", "Cidade onde Abraão parou no caminho da promessa."),
 ("Canaã", "Gênesis 12:5", "A terra prometida por Deus a Abraão e aos seus descendentes."),
 ("Siquém", "Gênesis 12:6", "Onde Abraão levantou um altar ao Senhor."),
 ("Betel", "Gênesis 28:19", "Onde Jacó sonhou com a escada que chegava ao céu."),
 ("Hebrom", "Gênesis 23:19", "Onde Abraão e Sara foram sepultados."),
 ("Beerseba", "Gênesis 21:31", "Poço do juramento, terra dos patriarcas."),
 ("Egito", "Êxodo 1:8", "Onde Israel foi escravo e de onde Deus o libertou."),
 ("Mar Vermelho", "Êxodo 14:21", "Deus abriu o mar e Israel passou a pé enxuto."),
 ("Monte Sinai", "Êxodo 19:20", "Onde Deus entregou a Lei a Moisés."),
 ("Deserto de Sinai", "Números 14:33", "Onde Israel caminhou quarenta anos."),
 ("Cades-Barneia", "Números 13:26", "De onde os espias foram enviados a Canaã."),
 ("Jericó", "Josué 6:20", "Cidade cujas muralhas caíram ao som das trombetas."),
 ("Gilgal", "Josué 4:19", "Onde Israel acampou ao entrar na terra prometida."),
 ("Ai", "Josué 8:1", "Cidade conquistada por Josué."),
 ("Gibeão", "Josué 10:12", "Onde o sol parou a pedido de Josué."),
 ("Jerusalém", "2 Samuel 5:7", "Cidade de Davi, onde foi construído o templo."),
 ("Belém", "Miquéias 5:2", "Cidade onde nasceu Jesus."),
 ("Nazaré", "Mateus 2:23", "Cidade onde Jesus cresceu."),
 ("Cafarnaum", "Mateus 4:13", "Cidade onde Jesus fez muitos milagres."),
 ("Mar da Galileia", "Mateus 14:25", "Onde Jesus andou sobre as águas."),
 ("Monte das Oliveiras", "Mateus 24:3", "Monte de onde Jesus subiu aos céus."),
 ("Getsêmani", "Mateus 26:36", "Jardim onde Jesus orou antes da cruz."),
 ("Gólgota", "Mateus 27:33", "O lugar da caveira, onde Jesus foi crucificado."),
 ("Betânia", "João 11:1", "Aldeia de Marta, Maria e Lázaro."),
 ("Samaria", "João 4:4", "Onde Jesus falou com a mulher samaritana."),
 ("João Batista no Jordão", "Mateus 3:13", "Rio Jordão, onde Jesus foi batizado."),
 ("Monte Tabor", "Mateus 17:1", "Monte da transfiguração de Jesus."),
 ("Cesaréia de Filipe", "Mateus 16:13", "Onde Pedro confessou que Jesus é o Cristo."),
 ("Tiro", "Mateus 15:21", "Cidade visitada por Jesus."),
 ("Sidom", "Mateus 11:21", "Cidade antiga da costa do Mediterrâneo."),
 ("Damasco", "Atos 9:3", "Onde Saulo se converteu e virou Paulo."),
 ("Antioquia", "Atos 11:26", "Onde os discípulos foram chamados cristãos pela primeira vez."),
 ("Tarso", "Atos 9:11", "Cidade natal do apóstolo Paulo."),
 ("Éfeso", "Atos 19:1", "Cidade onde Paulo pregou por dois anos."),
 ("Corinto", "Atos 18:1", "Cidade onde Paulo fundou uma igreja."),
 ("Atenas", "Atos 17:22", "Onde Paulo pregou no Areópago."),
 ("Roma", "Atos 28:16", "Capital do império, onde Paulo chegou preso e pregou."),
 ("Patmos", "Apocalipse 1:9", "Ilha onde João recebeu a revelação do Apocalipse."),
 ("Babilônia", "Daniel 1:1", "Onde Daniel viveu no cativeiro."),
 ("Nínive", "Jonas 1:2", "Cidade para onde Jonas foi pregar."),
 ("Monte Ararate", "Gênesis 8:4", "Onde a arca de Noé pousou."),
 ("Sodoma", "Gênesis 19:24", "Cidade destruída por causa do pecado."),
 ("Monte Carmelo", "1 Reis 18:19", "Onde Elias enfrentou os profetas de Baal."),
 ("Monte Moriá", "Gênesis 22:2", "Onde Abraão ofereceu Isaque."),
 ("Salém", "Gênesis 14:18", "Cidade de Melquisedeque, rei e sacerdote."),
 ("Esdras em Jerusalém", "Esdras 7:6", "Esdras ensinou a Lei ao povo que voltou do cativeiro."),
 ("Neemias e o muro", "Neemias 2:17", "Neemias reconstruiu os muros de Jerusalém."),
 ("Ester em Susã", "Ester 4:14", "Ester arriscou a vida para salvar o seu povo."),
 ("Jó em Uz", "Jó 1:1", "Terra de Jó, homem justo e paciente."),
 ("Mar Morto", "Gênesis 14:3", "Mar salgado perto de Sodoma e Gomorra."),
 ("Rio Eufrates", "Gênesis 2:14", "Um dos rios do Éden."),
 ("Monte Nebo", "Deuteronômio 34:1", "De onde Moisés viu a terra prometida."),
 ("Canaã de Josué", "Josué 1:2", "Terra que Josué conquistou com fé."),
 ("Pérgamo", "Apocalipse 2:12", "Uma das sete igrejas da Ásia."),
 ("Sardes", "Apocalipse 3:1", "Igreja chamada a despertar."),
 ("Laodicéia", "Apocalipse 3:14", "Igreja morna, chamada ao arrependimento."),
 ("Filadélfia", "Apocalipse 3:7", "Igreja fiel, com a porta aberta."),
 ("Esminha", "Apocalipse 2:8", "Igreja perseguida, mas rica em fé."),
 ("Tiatira", "Apocalipse 2:18", "Igreja chamada a segurar o que tem."),
 ("Filipos", "Atos 16:12", "Cidade onde Paulo fundou a primeira igreja na Europa."),
 ("Tessalônica", "Atos 17:1", "Cidade onde Paulo pregou por três sábados."),
]

BOOKS = ["Gênesis","Êxodo","Levítico","Números","Deuteronômio","Josué","Juízes","Rute","1 Samuel","2 Samuel","1 Reis","2 Reis","1 Crônicas","2 Crônicas","Esdras","Neemias","Ester","Jó","Salmos","Provérbios","Eclesiastes","Cantares","Isaías","Jeremias","Lamentações","Ezequiel","Daniel","Oséias","Joel","Amós","Obadias","Jonas","Miquéias","Naum","Habacuque","Sofonias","Ageu","Zacarias","Malaquias","Mateus","Marcos","Lucas","João","Atos","Romanos","1 Coríntios","2 Coríntios","Gálatas","Efésios","Filipenses","Colossenses","1 Tessalonicenses","2 Tessalonicenses","1 Timóteo","2 Timóteo","Tito","Filemom","Hebreus","Tiago","1 Pedro","2 Pedro","1 João","2 João","3 João","Judas","Apocalipse"]

ANIMATIONS = [
 ("Davi e Golias", "A história de Davi, o pastor que venceu o gigante.", [
  "Davi era um jovem pastor que cuidava das ovelhas do seu pai em Belém.",
  "O gigante Golias desafiava o exército de Israel todos os dias.",
  "Davi disse: eu vou lutar contra ele, porque Deus está comigo.",
  "Davi pegou cinco pedrinhas lisas do ribeiro e colocou na sua funda.",
  "Ele girou a funda, tacou a pedrinha, e ela acertou bem na testa do gigante.",
  "Golias caiu no chão. Davi venceu, porque confiou em Deus.",
 ]),
 ("Jonas e a baleia", "Jonas fugiu de Deus, mas Deus o trouxe de volta.", [
  "Deus mandou Jonas pregar em Nínive, mas Jonas fugiu de navio.",
  "Veio uma grande tempestade, e os marinheiros jogaram Jonas no mar.",
  "Um grande peixe engoliu Jonas, e ele ficou três dias na barriga do peixe.",
  "Jonas orou dentro do peixe, e Deus mandou o peixe vomitá-lo na praia.",
  "Jonas foi a Nínive e pregou, e toda a cidade se arrependeu.",
 ]),
 ("Jesus anda sobre as águas", "Jesus caminha sobre o mar e salva Pedro.", [
  "Os discípulos estavam no barco, no meio do mar, e o vento era forte.",
  "De madrugada, Jesus veio andando sobre as águas.",
  "Pedro disse: Senhor, manda-me ir ter contigo por cima das águas. E Jesus disse: Vem.",
  "Pedro andou sobre as águas, mas viu o vento, teve medo e começou a afundar.",
  "Pedro gritou: Senhor, salva-me! Jesus estendeu a mão e o segurou.",
  "Jesus levou Pedro de volta para o barco, e o vento parou. Eles o adoraram.",
 ]),
 ("Moisés e o Mar Vermelho", "Deus abre o mar para salvar o seu povo.", [
  "Faraó perseguia Israel com carros e cavalos até a beira do mar.",
  "Moisés estendeu a mão sobre o mar, e Deus mandou um vento forte.",
  "O mar se abriu, e Israel passou a pé enxuto, com paredes de água dos dois lados.",
  "Quando os egípcios entraram, as águas voltaram e cobriram todo o exército.",
  "Israel viu o grande livramento e cantou ao Senhor.",
 ]),
 ("A Arca de Noé", "Noé obedece a Deus e salva a sua família.", [
  "Deus mandou Noé construir uma grande arca, porque viria um dilúvio.",
  "Noé construiu a arca com fé, e os animais entraram de dois em dois.",
  "Veio a chuva por quarenta dias e quarenta noites, e as águas cobriram a terra.",
  "Depois, Deus mandou um vento, as águas baixaram e a arca pousou no monte Ararate.",
  "Noé saiu da arca e Deus colocou o arco-íris no céu como sinal da sua aliança.",
 ]),
 ("A Criação", "Deus cria o céu, a terra e tudo o que existe.", [
  "No primeiro dia, Deus disse: Haja luz. E houve luz.",
  "Deus separou as águas, fez o céu, a terra seca e os mares.",
  "Deus fez o sol, a lua e as estrelas para governarem o dia e a noite.",
  "Deus fez os peixes do mar, as aves do céu e os animais da terra.",
  "No sexto dia, Deus criou o homem e a mulher à sua imagem.",
  "No sétimo dia, Deus descansou de toda a obra que tinha feito.",
 ]),
 ("Daniel na cova dos leões", "Daniel ora a Deus e é livrado dos leões.", [
  "Daniel orava três vezes ao dia, com as janelas abertas para Jerusalém.",
  "Invejosos fizeram o rei assinar uma lei proibindo orar a outro deus.",
  "Daniel continuou orando, e foi jogado na cova dos leões.",
  "Deus mandou o seu anjo e fechou a boca dos leões. Daniel não se feriu.",
  "O rei tirou Daniel da cova e disse: o Deus de Daniel é o Deus vivo.",
 ]),
 ("O nascimento de Jesus", "Jesus nasce em Belém.", [
  "Maria e José viajaram para Belém, e não havia lugar na estalagem.",
  "Jesus nasceu e foi deitado numa manjedoura.",
  "Anjos anunciaram aos pastores: hoje vos nasceu o Salvador.",
  "Os pastores foram depressa e encontraram o menino na manjedoura.",
  "Os magos seguiram a estrela e adoraram Jesus com ouro, incenso e mirra.",
 ]),
 ("Jesus acalma a tempestade", "Jesus tem poder sobre o vento e o mar.", [
  "Jesus entrou no barco com os discípulos e dormiu.",
  "Veio uma grande tempestade, e as ondas cobriam o barco.",
  "Os discípulos acordaram Jesus: Senhor, salva-nos, que perecemos!",
  "Jesus levantou-se e disse ao vento e ao mar: Cala-te, aquieta-te.",
  "Fez-se uma grande bonança, e os discípulos disseram: Quem é este?",
 ]),
]

TOPICS = [
 ("Fé", "A fé é a certeza das coisas que se esperam. Hebreus 11:1. Crer é confiar em Deus mesmo sem ver."),
 ("Oração", "Orar é falar com Deus. Jesus ensinou a orar com sinceridade, como um filho fala com o Pai. Mateus 6:9."),
 ("Perdão", "Deus perdoa quem se arrepende. E nós devemos perdoar uns aos outros, como Deus nos perdoou. Efésios 4:32."),
 ("Graça", "A graça é o favor de Deus que não merecemos: pela graça somos salvos, por meio da fé. Efésios 2:8."),
 ("Salvação", "Quem crê em Jesus e o confessa como Senhor é salvo. Romanos 10:9."),
 ("Arrependimento", "Arrepender-se é mudar de direção: deixar o pecado e voltar para Deus. Atos 3:19."),
 ("Batismo", "O batismo é o mergulho nas águas, símbolo de morrer para o pecado e nascer para uma vida nova. Romanos 6:4."),
 ("Espírito Santo", "O Espírito Santo consola, ensina e dá poder para testemunhar de Jesus. João 14:26."),
 ("Igreja", "A igreja é o povo de Deus reunido, o corpo de Cristo. Cada um tem um dom para servir. 1 Coríntios 12:27."),
 ("Volta de Jesus", "Jesus voltará com poder e glória. Por isso devemos viver preparados, em fé e santidade. Mateus 24:44."),
 ("Amor de Deus", "Deus é amor, e quem está em amor está em Deus. 1 João 4:8."),
 ("Paz", "A paz de Deus guarda o coração de quem confia nele. Filipenses 4:7."),
]

HYMNS = [
 ("Grandioso és Tu", [0,2,4,5,7,9,11,12]),
 ("Quão grande és", [0,0,4,4,5,5,4,2]),
 ("Castelo Forte", [0,4,7,9,7,5,4,2,0]),
 ("Agnus Dei", [7,5,4,2,0,2,4,5]),
 ("Rude Cruz", [0,2,4,7,7,5,4,2]),
 ("Vem, Espírito", [4,5,7,9,7,5,4,2]),
]

QA = [
 ("Quem ficou três dias na barriga da baleia?", ["Jonas","Davi","Moisés","Pedro"], 0),
 ("Quem construiu a arca?", ["Noé","Abraão","Jacó","José"], 0),
 ("Quem derrotou o gigante Golias?", ["Davi","Saul","Jonas","Sansão"], 0),
 ("Quem foi vendido pelos irmãos e foi para o Egito?", ["José","Benjamim","Judá","Rúben"], 0),
 ("Qual foi o primeiro homem criado por Deus?", ["Adão","Caim","Abel","Sete"], 0),
 ("Quem foi a mãe de Jesus?", ["Maria","Marta","Isabel","Ana"], 0),
 ("Quem batizou Jesus no rio Jordão?", ["João Batista","Pedro","Tiago","André"], 0),
 ("Quantos dias Deus criou o mundo?", ["6 dias","3 dias","7 dias","10 dias"], 0),
 ("Qual é o primeiro livro da Bíblia?", ["Gênesis","Êxodo","Salmos","Mateus"], 0),
 ("Qual é o último livro da Bíblia?", ["Apocalipse","Malaquias","Judas","João"], 0),
 ("Quem foi o homem mais forte da Bíblia?", ["Sansão","Golias","Davi","Saul"], 0),
 ("Quem interpretou os sonhos de Faraó?", ["José","Moisés","Daniel","Davi"], 0),
 ("Quem foi jogado na cova dos leões?", ["Daniel","Davi","Elias","Eliseu"], 0),
 ("Quem subiu ao monte e recebeu as tábuas da Lei?", ["Moisés","Abraão","Arão","Josué"], 0),
 ("Qual mar Deus abriu para Israel passar?", ["Mar Vermelho","Mar Morto","Mar da Galileia","Mar Mediterrâneo"], 0),
 ("Quem traiu Jesus por trinta moedas de prata?", ["Judas Iscariotes","Pedro","Tomé","Mateus"], 0),
 ("Quem negou Jesus três vezes?", ["Pedro","João","Tiago","André"], 0),
 ("Quem foi o primeiro rei de Israel?", ["Saul","Davi","Salomão","Jeroboão"], 0),
 ("Quem construiu o templo de Jerusalém?", ["Salomão","Davi","Zorobabel","Herodes"], 0),
 ("Qual profeta foi levado ao céu num redemoinho?", ["Elias","Eliseu","Isaías","Jeremias"], 0),
 ("Quem foi a mulher juíza de Israel?", ["Débora","Rute","Ester","Sara"], 0),
 ("Quem foi a rainha que salvou os judeus?", ["Ester","Vasti","Jezabel","Abigail"], 0),
 ("Qual discípulo andou sobre as águas com Jesus?", ["Pedro","João","Tiago","Tomé"], 0),
 ("Quem foi o apóstolo dos gentios?", ["Paulo","Pedro","Barnabé","Silas"], 0),
 ("Em qual cidade Jesus nasceu?", ["Belém","Nazaré","Jerusalém","Cafarnaum"], 0),
 ("Quantos apóstolos Jesus escolheu?", ["12","10","7","70"], 0),
 ("Qual é o maior mandamento?", ["Amar a Deus sobre todas as coisas","Não matar","Guardar o sábado","Honrar pai e mãe"], 0),
 ("O que Jesus transformou em vinho nas bodas de Caná?", ["Água","Pão","Azeite","Leite"], 0),
 ("Quem foi o pai de Isaque?", ["Abraão","Isaque","Jacó","Ló"], 0),
 ("Quem foi o filho da promessa de Abraão?", ["Isaque","Ismael","Jacó","José"], 0),
 ("Quantos filhos teve Jacó?", ["12","10","7","14"], 0),
 ("Qual irmão de José foi o mais novo?", ["Benjamim","Judá","Levi","Simeão"], 0),
 ("Quem foi a esposa de Isaque?", ["Rebeca","Sara","Raquel","Lia"], 0),
 ("Quem enganou Isaque e recebeu a bênção?", ["Jacó","Esaú","Ismael","Ló"], 0),
 ("Quem lutou com o anjo e teve o nome mudado para Israel?", ["Jacó","Abraão","Moisés","José"], 0),
 ("Qual foi a primeira praga do Egito?", ["Água em sangue","Rãs","Piolhos","Trevas"], 0),
 ("Quem foi o irmão de Moisés?", ["Arão","Josué","Calebe","Hur"], 0),
 ("Quem foi a irmã de Moisés?", ["Miriã","Débora","Ana","Noemi"], 0),
 ("Quem sucedeu Moisés e levou Israel a Canaã?", ["Josué","Calebe","Arão","Gideão"], 0),
 ("Qual cidade caiu com o som das trombetas?", ["Jericó","Ai","Gibeão","Jerusalém"], 0),
 ("Quem foi o juiz que derrotou os midianitas com 300 homens?", ["Gideão","Sansão","Jéfté","Eúde"], 0),
 ("Quem foi o profeta que ungiu Davi rei?", ["Samuel","Natã","Gade","Elias"], 0),
 ("Quem foi o melhor amigo de Davi?", ["Jônatas","Abner","Joabe","Abiatar"], 0),
 ("Quem foi a esposa de Davi que era mulher de Urias?", ["Bate-Seba","Mical","Abigail","Ainoã"], 0),
 ("Quem foi o filho de Davi que construiu o templo?", ["Salomão","Absalão","Adonias","Natan"], 0),
 ("Quantos provérbios escreveu Salomão?", ["3.000","1.000","700","500"], 0),
 ("Quem foi o profeta levado ao céu numa carruagem de fogo?", ["Elias","Enoque","Eliseu","Moisés"], 0),
 ("Quem pediu porção dobrada do espírito de Elias?", ["Eliseu","Geazi","Obadias","Naamã"], 0),
 ("Quem foi curado da lepra ao mergulhar no Jordão?", ["Naamã","Geazi","Ben-Hadade","Azael"], 0),
 ("Qual profeta ficou mudo por não crer no anjo?", ["Zacarias","Malaquias","Ageu","Joel"], 0),
 ("Quem anunciou o nascimento de Jesus a Maria?", ["Gabriel","Miguel","Rafael","Uriel"], 0),
 ("Quem foi o primo de Jesus que preparou o caminho?", ["João Batista","Tiago","Judas","Simão"], 0),
 ("Em qual rio Jesus foi batizado?", ["Jordão","Eufrates","Nilo","Tigre"], 0),
 ("Quantos dias Jesus jejuou no deserto?", ["40 dias","30 dias","7 dias","3 dias"], 0),
 ("Quem tentou Jesus no deserto?", ["O diabo","Faraó","Herodes","Pilatos"], 0),
 ("Qual foi o primeiro milagre de Jesus?", ["Água em vinho","Multiplicar pães","Curar o leproso","Andar sobre as águas"], 0),
 ("Quantos pães Jesus multiplicou para 5 mil homens?", ["5 pães","7 pães","2 pães","12 pães"], 0),
 ("Quem Jesus ressuscitou depois de 4 dias no túmulo?", ["Lázaro","Jairo","O filho da viúva","Estêvão"], 0),
 ("Quem foi a mulher que tocou nas vestes de Jesus e foi curada?", ["A mulher do fluxo de sangue","Maria Madalena","Marta","A samaritana"], 0),
 ("Quem subiu na árvore para ver Jesus passar?", ["Zaqueu","Nicodemos","José de Arimateia","Simão"], 0),
 ("Quem pediu o corpo de Jesus para sepultar?", ["José de Arimateia","Nicodemos","Pilatos","Herodes"], 0),
 ("Quem foi o primeiro mártir da igreja?", ["Estêvão","Tiago","Paulo","Barnabé"], 0),
 ("Quem guardava as roupas dos que apedrejaram Estêvão?", ["Saulo","Pedro","João","Filipe"], 0),
 ("Em qual estrada Saulo se converteu?", ["Estrada de Damasco","Estrada de Jericó","Estrada de Emaús","Estrada de Gaza"], 0),
 ("Quem foi o companheiro de Paulo na primeira viagem?", ["Barnabé","Silas","Timóteo","Lucas"], 0),
 ("Quem foi o jovem discípulo de Paulo?", ["Timóteo","Tito","Filemom","Onésimo"], 0),
 ("Quem escreveu a maior parte das cartas do Novo Testamento?", ["Paulo","Pedro","João","Tiago"], 0),
 ("Qual é o capítulo do amor?", ["1 Coríntios 13","João 3","Salmos 23","Romanos 8"], 0),
 ("Qual salmo diz: O Senhor é o meu pastor?", ["Salmos 23","Salmos 91","Salmos 1","Salmos 100"], 0),
 ("Qual versículo diz: Porque Deus amou o mundo?", ["João 3:16","João 1:1","Mateus 5:16","Romanos 3:23"], 0),
 ("Quem disse: Eu sou o caminho, a verdade e a vida?", ["Jesus","Pedro","Paulo","João Batista"], 0),
 ("Quem disse: Posso todas as coisas naquele que me fortalece?", ["Paulo","Pedro","Davi","Salomão"], 0),
 ("Qual é o fruto do Espírito citado primeiro em Gálatas 5:22?", ["Amor","Paz","Alegria","Fé"], 0),
 ("Quantos frutos do Espírito há em Gálatas 5:22?", ["9","7","12","3"], 0),
 ("Quem foi o homem que viveu mais tempo, com 969 anos?", ["Matusalém","Noé","Adão","Enoque"], 0),
 ("Quem foi arrebatado por Deus sem ver a morte?", ["Enoque","Elias","Moisés","Eliseu"], 0),
 ("Quem foi a sogra de Rute?", ["Noemi","Orfa","Ana","Sara"], 0),
 ("Quem foi o marido de Rute depois de Boaz?", ["Boaz","Mahlon","Elimeleque","Quiliom"], 0),
 ("Qual livro conta a história de Rute?", ["Rute","Juízes","1 Samuel","Ester"], 0),
 ("Quem foi o rei que viu a escrita na parede?", ["Belsazar","Nabucodonosor","Dario","Ciro"], 0),
 ("Quem interpretou o sonho da estátua de Nabucodonosor?", ["Daniel","José","Ezequiel","Jeremias"], 0),
 ("Quais foram os três amigos de Daniel na fornalha?", ["Sadraque, Mesaque e Abede-Nego","Davi, Jônatas e Saul","Pedro, Tiago e João","Elias, Eliseu e Geazi"], 0),
 ("Quem foi o profeta do vale de ossos secos?", ["Ezequiel","Jeremias","Isaías","Daniel"], 0),
 ("Quem chorou por Jerusalém e escreveu Lamentações?", ["Jeremias","Isaías","Ezequiel","Miquéias"], 0),
 ("Quem foi o profeta que casou com uma mulher infiel como sinal?", ["Oséias","Joel","Amós","Jonas"], 0),
 ("Quem disse: O justo viverá pela fé?", ["Habacuque","Sofonias","Ageu","Malaquias"], 0),
 ("Qual é o menor livro do Antigo Testamento?", ["Obadias","Joel","Jonas","Naum"], 0),
 ("Qual é o menor versículo da Bíblia?", ["Jesus chorou. (João 11:35)","Não matarás.","Orai sem cessar.","Deus é amor."], 0),
 ("Quantos livros tem a Bíblia?", ["66","70","72","60"], 0),
 ("Quantos livros tem o Antigo Testamento?", ["39","27","40","36"], 0),
 ("Quantos livros tem o Novo Testamento?", ["27","39","26","30"], 0),
 ("Quem escreveu o livro de Apocalipse?", ["João","Paulo","Pedro","Tiago"], 0),
 ("Em qual ilha João recebeu o Apocalipse?", ["Patmos","Chipre","Creta","Malta"], 0),
 ("Quem foi o discípulo amado?", ["João","Pedro","Tiago","André"], 0),
 ("Quem duvidou da ressurreição até ver as feridas?", ["Tomé","Filipe","Bartolomeu","Mateus"], 0),
 ("Quem foi o cobrador de impostos que virou apóstolo?", ["Mateus","Zaqueu","Judas","Simão"], 0),
 ("Quem foi o apóstolo que pregou no dia de Pentecostes?", ["Pedro","Paulo","João","Tiago"], 0),
 ("Quantas pessoas se converteram no dia de Pentecostes?", ["Cerca de 3 mil","Cerca de 5 mil","Cerca de 120","Cerca de 500"], 0),
 ("Qual foi o dom que desceu no Pentecostes?", ["Espírito Santo","Fogo do céu","Anjos","Profecia"], 0),
 ("Quem disse: Eis que estou à porta e bato?", ["Jesus","Pedro","Paulo","João"], 0),
]

# Embaralhar as alternativas de forma determinística (a correta nem sempre é a 1ª)
import random
random.seed(7)
QUIZ = []
for q, opts, _ in QA:
    idx = list(range(len(opts)))
    random.shuffle(idx)
    new_opts = [opts[i] for i in idx]
    QUIZ.append({"q": q, "o": new_opts, "a": new_opts.index(opts[0])})
assert len(QUIZ) == 100, len(QUIZ)

def esc(s):
    return html.escape(s, quote=True)

verses_html = "".join(
    f'<article class="card"><h3>{esc(r)}</h3><p class="verso">“{esc(t)}”</p><p>{esc(e)}</p>'
    f'<button onclick="falar({json.dumps(t + " " + e, ensure_ascii=False)})">🔊 Ouvir</button> '
    f'<button onclick="copiar({json.dumps(t, ensure_ascii=False)})">📋 Copiar</button></article>'
    for r, t, e in VERSES)

places_html = "".join(
    f'<button class="lugar" onclick="mostrarLugar({i})">{esc(n)}</button>'
    for i, (n, _, _) in enumerate(PLACES))

books_html = "".join(f'<span class="livro">{i+1}. {esc(b)}</span>' for i, b in enumerate(BOOKS))

anim_html = ""
for ai, (title, desc, pages) in enumerate(ANIMATIONS):
    pages_js = json.dumps(pages, ensure_ascii=False)
    anim_html += (f'<article class="card"><h3>📖 {esc(title)}</h3><p>{esc(desc)}</p>'
      f'<div class="livro-anim" id="anim-{ai}"><div class="pagina" id="anim-pag-{ai}"></div>'
      f'<div class="bonequinho" id="anim-bone-{ai}">🧒</div></div>'
      f'<p id="anim-leg-{ai}"></p>'
      f'<button onclick="tocarAnimacao({ai})">▶ Ouvir e ver</button> '
      f'<button onclick="pararAnimacao({ai})">⏸ Parar</button></article>')

topics_html = "".join(
    f'<article class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p>'
    f'<button onclick="falar({json.dumps(d, ensure_ascii=False)})">🔊 Ouvir explicação</button></article>'
    for t, d in TOPICS)

hymns_html = "".join(
    f'<article class="card"><h3>🎵 {esc(n)}</h3>'
    f'<button onclick="tocarHino({i})">🎷 Tocar instrumental</button> '
    f'<button onclick="pararAudio()">⏸ Parar</button></article>'
    for i, (n, _) in enumerate(HYMNS))

HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Varanda Gospel — Versículos e Orações</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,serif;background:#f5efe0;color:#2b3a55}
header{background:linear-gradient(#7fb3d5,#a8c8e0);color:#fff;text-align:center;padding:28px 12px}
header h1{margin:0;font-size:2.2em}
header .logo{font-size:2.6em}
nav{position:sticky;top:0;background:#2b3a55;padding:8px;text-align:center;z-index:10}
nav a{color:#fff;margin:0 8px;text-decoration:none;font-size:.95em}
section{max-width:900px;margin:0 auto;padding:24px 14px}
h2{color:#1f4e79;border-bottom:2px solid #c0392b;padding-bottom:6px}
.impacto{color:#c0392b;font-weight:bold}
.card{background:#fff;border:1px solid #d8c9a3;border-radius:12px;padding:16px;margin:12px 0;box-shadow:0 2px 6px rgba(0,0,0,.08)}
.verso{font-size:1.25em;color:#fff;background:#7fb3d5;padding:14px;border-radius:8px}
button{background:#1f4e79;color:#fff;border:0;border-radius:8px;padding:10px 16px;font-size:1em;cursor:pointer;margin:4px 4px 4px 0}
button:hover{background:#2e6da4}
input,select{padding:10px;border-radius:8px;border:1px solid #aaa;font-size:1em;width:100%;max-width:320px;margin:4px 0}
.lugar{background:#eaf2f8;color:#1f4e79;border:1px solid #7fb3d5;margin:3px;padding:8px 10px}
.livro{display:inline-block;background:#fff;border:1px solid #d8c9a3;border-radius:8px;padding:6px 10px;margin:3px}
.livro-anim{position:relative;background:#fff8e1;border:2px solid #b5893c;border-radius:10px;min-height:150px;padding:18px;margin:10px 0;overflow:hidden}
.pagina{font-size:1.15em;line-height:1.5}
.bonequinho{font-size:44px;position:absolute;right:14px;bottom:8px;transition:left 1s}
.bonequinho.andando{animation:andar 1s infinite alternate}
@keyframes andar{from{transform:translateY(0) rotate(-4deg)}to{transform:translateY(-8px) rotate(4deg)}}
#mapa{position:relative;background:#dff0d8;border:2px solid #6a9a5b;border-radius:12px;min-height:220px;padding:16px}
#guia{font-size:52px;position:absolute;left:10px;top:10px;transition:all 1.2s ease}
#guia.andando{animation:andar 1s infinite alternate}
#botQuiz{font-size:64px;text-align:center}
#botQuiz .boca{display:inline-block;width:22px;height:10px;background:#c0392b;border-radius:0 0 12px 12px;vertical-align:middle}
#botQuiz.falando .boca{animation:boca .25s infinite alternate}
@keyframes boca{from{transform:scaleY(.4)}to{transform:scaleY(1.4)}}
#iaBot{font-size:56px}
#iaBot.falando{animation:andar .5s infinite alternate}
.opcao{display:block;width:100%;text-align:left;background:#eaf2f8;color:#1f4e79;margin:6px 0}
#quizTimer{font-weight:bold;color:#c0392b}
#premio{display:none;background:#fff8d6;border:3px solid gold;border-radius:12px;padding:16px;text-align:center}
footer{background:#2b3a55;color:#fff;text-align:center;padding:24px 12px}
#painelDono{background:#fff;color:#222;border-radius:12px;max-width:600px;margin:16px auto;padding:16px;text-align:left}
.painel-dados{white-space:pre-wrap;text-align:left}
</style>
</head>
<body>
<header>
<div class="logo">✦ Varanda Gospel</div>
<h1>Cristo vive</h1>
<p>Versículos, orações, estudo bíblico, mapa, EBD Kids, animações, hinos e quiz — tudo pela Palavra de Deus.</p>
</header>
<nav>
<a href="#versiculos">Versículos</a><a href="#estudo">Estudo Bíblico</a><a href="#biblioteca">Biblioteca</a>
<a href="#mapa-sec">Mapa Bíblico</a><a href="#ebd">EBD Kids</a><a href="#animacoes">Animações</a>
<a href="#hinos">Hinos</a><a href="#ia">IA Falada</a><a href="#quiz-sec">Quiz</a>
</nav>

<section id="versiculos"><h2>📖 Versículos do dia</h2>
<p>Toque em <b>Ouvir</b> para escutar o versículo e a explicação com a voz do aparelho.</p>
__VERSES__
</section>

<section id="estudo"><h2>📚 Estudo Bíblico</h2>
<p>Explique um assunto da Bíblia, com base na Palavra. Toque para ouvir a explicação completa.</p>
__TOPICS__
</section>

<section id="biblioteca"><h2>📚 Biblioteca Bíblica</h2>
<p>Assuntos para estudar: fé, oração, perdão, graça, salvação, arrependimento, batismo, Espírito Santo, igreja, volta de Jesus, amor de Deus e paz — todos no Estudo Bíblico acima. Abaixo, os 66 livros da Bíblia:</p>
<div>__BOOKS__</div>
</section>

<section id="mapa-sec"><h2>🗺️ Mapa Bíblico — 62 lugares</h2>
<p>O profetinho caminha até o lugar que você tocar. Toque num lugar:</p>
<div id="mapa"><div id="guia">🧑‍🦳</div><p id="lugarTexto">Toque num lugar do mapa para o guia caminhar até lá e contar a história.</p></div>
<div>__PLACES__</div>
</section>

<section id="ebd"><h2>👧🧒 EBD Kids — A Grande Viagem</h2>
<p>O camelinho viaja pelos 66 livros da Bíblia, de Gênesis a Apocalipse. Toque num livro para ouvir a explicação, contada de forma simples para as crianças.</p>
<div>__BOOKS__</div>
<p><button onclick="falar('A Grande Viagem: vamos viajar pelos 66 livros da Bíblia, de Gênesis até Apocalipse, ouvindo a história de cada livro.')">🐪 Ouvir a Grande Viagem</button></p>
</section>

<section id="animacoes"><h2>🎬 Animações Bíblicas</h2>
<p>As histórias são contadas sozinhas: o livro vira a página automaticamente, com o barulhinho de virar a página e o bonequinho se movendo. Toque em <b>Ouvir e ver</b>.</p>
__ANIM__
</section>

<section id="hinos"><h2>🎵 Cantinho dos Hinos</h2>
<p>Só a melodia, com instrumental de vários instrumentos: saxofone, órgão, violão, baixo e flauta. Sem voz cantada.</p>
__HYMNS__
</section>

<section id="ia"><h2>🤖 IA Falada</h2>
<p>Pergunte falando ou escrevendo. A IA responde com base na Bíblia e fala a resposta.</p>
<div id="iaBot">🤖</div>
<input id="iaPergunta" placeholder="Ex.: Quem foi Moisés? O que é fé? João 5">
<button onclick="iaResponder()">Perguntar</button>
<button onclick="iaOuvir()">🎤 Falar pergunta</button>
<p id="iaResposta"></p>
</section>

<section id="quiz-sec"><h2>🏆 Quiz Bíblico</h2>
<p>100 perguntas. Cada pergunta tem 10 segundos. A cada 10 acertos, parabéns! Com <b>50 acertos</b> você ganha o <b>certificado</b> e com <b>100 acertos</b> o <b>diploma</b>. Seu nome e @ ficam guardados no servidor para o dono ver quem ganhou.</p>
<div id="botQuiz">🤖<span class="boca"></span></div>
<label>Seu nome: <input id="quizNome" placeholder="Seu nome"></label><br>
<label>Seu @ do Instagram: <input id="quizAt" placeholder="@seuinstagram"></label><br>
<button onclick="iniciarQuiz()">▶ Começar o quiz</button>
<button onclick="pararQuiz()">⏹ Parar</button>
<p id="quizStatus"></p>
<p id="quizTimer"></p>
<h3 id="quizPergunta"></h3>
<div id="quizOpcoes"></div>
<div id="premio">
  <h3 id="premioTitulo"></h3>
  <p id="premioTexto"></p>
  <canvas id="premioCanvas" width="1240" height="960" style="max-width:100%"></canvas><br>
  <button onclick="baixarPremio()">⬇ Baixar certificado / diploma (imagem)</button>
  <p>Baixe a imagem e, se quiser, poste nos seus status marcando a Varanda Gospel (@matheusfelipe.ev).</p>
</div>
</section>

<footer>
<p><b>Fundador: Matheus Felipe</b></p>
<p>Varanda Gospel — Versículos e Orações • Cristo vive</p>
<div id="painelDono">
  <h3>🔒 Painel do Dono</h3>
  <p>Só o dono vê o medidor de público e quem ganhou o certificado e o diploma. Digite o código do dono:</p>
  <input id="codigoDono" type="password" placeholder="Código do dono">
  <button onclick="abrirPainel()">Abrir painel</button>
  <p id="painelMsg"></p>
  <div id="painelDados" class="painel-dados"></div>
</div>
</footer>

<script>
const VERSES = __VERSES_JSON__;
const PLACES = __PLACES_JSON__;
const BOOKS = __BOOKS_JSON__;
const ANIMACOES = __ANIM_JSON__;
const HYMNS = __HYMNS_JSON__;
const QUIZ = __QUIZ_JSON__;

// ---------- voz do aparelho ----------
let vozPt = null;
function carregarVozes(){ const vs = speechSynthesis.getVoices(); vozPt = vs.find(v=>v.lang && v.lang.toLowerCase().startsWith('pt')) || vs[0] || null; }
if ('speechSynthesis' in window){ carregarVozes(); speechSynthesis.onvoiceschanged = carregarVozes; }
function falar(texto, aoFim){
  if (!('speechSynthesis' in window)) return;
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(texto);
  if (vozPt) u.voice = vozPt;
  u.lang = 'pt-BR'; u.rate = 0.95;
  if (aoFim) u.onend = aoFim;
  speechSynthesis.speak(u);
}
function pararAudio(){ if ('speechSynthesis' in window) speechSynthesis.cancel(); if (audioCtx) audioCtx.close(), audioCtx = null; }
function copiar(t){ if (navigator.clipboard) navigator.clipboard.writeText(t); alert('Copiado!'); }
fetch('/api/visit', {method:'POST'}).catch(()=>{});

// ---------- mapa ----------
function mostrarLugar(i){
  const p = PLACES[i];
  const guia = document.getElementById('guia');
  guia.classList.add('andando');
  guia.style.left = (10 + (i % 8) * 10) + '%';
  guia.style.top = (10 + Math.floor(i / 8) * 14) + 'px';
  document.getElementById('lugarTexto').textContent = p[0] + ' — ' + p[1] + '. ' + p[2];
  setTimeout(()=>guia.classList.remove('andando'), 1300);
  falar(p[0] + '. ' + p[2]);
}

// ---------- som de virar página (WebAudio) ----------
let audioCtx = null;
function ctx(){ if (!audioCtx) audioCtx = new (window.AudioContext||window.webkitAudioContext)(); return audioCtx; }
function somPagina(){
  try{
    const c = ctx(), dur = 0.25, buf = c.createBuffer(1, c.sampleRate*dur, c.sampleRate);
    const d = buf.getChannelData(0);
    for (let i=0;i<d.length;i++) d[i] = (Math.random()*2-1) * (1 - i/d.length);
    const src = c.createBufferSource(); src.buffer = buf;
    const f = c.createBiquadFilter(); f.type='bandpass'; f.frequency.value=1800;
    const g = c.createGain(); g.gain.value=0.25;
    src.connect(f); f.connect(g); g.connect(c.destination); src.start();
  }catch(e){}
}

// ---------- animações automáticas ----------
const animTimers = {};
function tocarAnimacao(ai){
  pararAnimacao(ai);
  const pag = document.getElementById('anim-pag-'+ai);
  const leg = document.getElementById('anim-leg-'+ai);
  const bone = document.getElementById('anim-bone-'+ai);
  const pages = ANIMACOES[ai].pages;
  let i = 0;
  function mostrar(){
    if (i >= pages.length){ leg.textContent = 'Fim da história. Que Deus abençoe você!'; return; }
    pag.textContent = pages[i];
    leg.textContent = 'Página ' + (i+1) + ' de ' + pages.length;
    bone.classList.add('andando');
    somPagina();
    falar(pages[i]);
    i++;
    animTimers[ai] = setTimeout(mostrar, 7000);
  }
  mostrar();
}
function pararAnimacao(ai){ if (animTimers[ai]) clearTimeout(animTimers[ai]); pararAudio(); }

// ---------- hinos: instrumental com vários instrumentos ----------
const NOTAS = [261.63,293.66,329.63,349.23,392.00,440.00,493.88,523.25,587.33,659.25,698.46,783.99,880.00];
function nota(freq, t0, dur, tipo, vol, filtro){
  const c = ctx();
  const o = c.createOscillator(); o.type = tipo; o.frequency.value = freq;
  const f = c.createBiquadFilter(); f.type='lowpass'; f.frequency.value = filtro || 3000;
  const g = c.createGain();
  g.gain.setValueAtTime(0, t0);
  g.gain.linearRampToValueAtTime(vol, t0+0.08);
  g.gain.setValueAtTime(vol, t0+dur-0.15);
  g.gain.linearRampToValueAtTime(0.0001, t0+dur);
  // vibrato suave no saxofone
  if (tipo==='sawtooth'){
    const lfo = c.createOscillator(); lfo.frequency.value=5.3;
    const lg = c.createGain(); lg.gain.value=6;
    lfo.connect(lg); lg.connect(o.frequency); lfo.start(t0); lfo.stop(t0+dur);
  }
  o.connect(f); f.connect(g); g.connect(c.destination);
  o.start(t0); o.stop(t0+dur+0.05);
}
function tocarHino(hi){
  pararAudio();
  const c = ctx(); const t0 = c.currentTime + 0.1;
  const mel = HYMNS[hi].mel;
  mel.forEach((n, i)=>{
    const t = t0 + i*0.55, f = NOTAS[n];
    nota(f, t, 0.55, 'sawtooth', 0.09, 1800);   // saxofone (melodia)
    nota(f/2, t, 0.55, 'sine', 0.05, 800);      // corpo grave do sax
    nota(f, t, 0.55, 'sine', 0.03, 2500);       // flauta, toque suave
    if (i % 2 === 0) nota(f*0.5, t, 1.0, 'triangle', 0.05, 600); // baixo
    if (i % 4 === 0){ nota(f*0.75, t, 1.6, 'sine', 0.04, 1200); nota(f, t, 1.6, 'sine', 0.03, 1200); } // órgão / cordas
    if (i % 2 === 1) nota(NOTAS[(n+4)%NOTAS.length], t, 0.3, 'triangle', 0.03, 2000); // violão dedilhado
  });
  falar('Tocando o hino ' + HYMNS[hi].nome + ' com instrumental.');
}

// ---------- IA Falada ----------
function iaResponder(){
  const q = document.getElementById('iaPergunta').value.trim().toLowerCase();
  const r = document.getElementById('iaResposta');
  const bot = document.getElementById('iaBot');
  if (!q){ r.textContent = 'Escreva ou fale uma pergunta.'; return; }
  let resp = 'Na Bíblia, encontramos resposta para isso. Busque em oração e leia a Palavra de Deus todos os dias. Se quiser, pergunte sobre fé, oração, perdão, graça, salvação ou um versículo, como João 3:16.';
  for (const v of VERSES){ if (q.includes(v[0].toLowerCase().split(':')[0]) || q.includes(v[0].toLowerCase())) { resp = v[0] + ': ' + v[1] + ' ' + v[2]; break; } }
  const temas = {'fé':'A fé é a certeza das coisas que se esperam. Hebreus 11:1.','oração':'Orar é falar com Deus, como um filho fala com o Pai.','perdão':'Deus perdoa quem se arrepende, e nós devemos perdoar uns aos outros.','graça':'Pela graça somos salvos, por meio da fé. Efésios 2:8.','moisés':'Moisés libertou Israel do Egito, guiado por Deus, e recebeu a Lei no monte Sinai.','davi':'Davi foi pastor, venceu Golias com fé em Deus e foi rei de Israel.','jesus':'Jesus é o Filho de Deus, morreu na cruz pelos nossos pecados e ressuscitou. João 3:16.','paz':'A paz de Deus guarda o coração de quem confia nele. Filipenses 4:7.'};
  for (const k in temas){ if (q.includes(k)) { resp = temas[k]; break; } }
  r.textContent = resp;
  bot.classList.add('falando');
  falar(resp, ()=>bot.classList.remove('falando'));
}
function iaOuvir(){
  const Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!Rec){ alert('Este navegador não tem reconhecimento de voz. Escreva a pergunta.'); return; }
  const rec = new Rec(); rec.lang='pt-BR';
  rec.onresult = e => { document.getElementById('iaPergunta').value = e.results[0][0].transcript; iaResponder(); };
  rec.onerror = ()=>alert('Não consegui ouvir. Tente de novo ou escreva a pergunta.');
  rec.start();
}

// ---------- Quiz ----------
let quizIdx=0, quizPontos=0, quizTimerId=null, quizTempo=0, quizAtivo=false, premioKind=null;
function embaralhar(a){ for (let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }
function iniciarQuiz(){
  if (!document.getElementById('quizNome').value.trim()){ alert('Escreva seu nome antes de começar.'); return; }
  quizIdx=0; quizPontos=0; quizAtivo=true;
  document.getElementById('premio').style.display='none';
  document.getElementById('quizStatus').textContent='Boa sorte! Que Deus abençoe você.';
  mostrarPergunta();
}
function pararQuiz(){ quizAtivo=false; if (quizTimerId) clearInterval(quizTimerId); pararAudio(); document.getElementById('quizStatus').textContent='Quiz parado. Seus pontos foram zerados.'; quizPontos=0; }
function mostrarPergunta(){
  if (!quizAtivo) return;
  if (quizIdx >= QUIZ.length){ fimQuiz(); return; }
  const q = QUIZ[quizIdx];
  document.getElementById('quizPergunta').textContent = (quizIdx+1) + '. ' + q.q;
  document.getElementById('quizStatus').textContent = 'Pontos: ' + quizPontos + ' de ' + quizIdx + ' respondidas.';
  const box = document.getElementById('quizOpcoes'); box.innerHTML='';
  q.o.forEach((op, i)=>{
    const b = document.createElement('button');
    b.className='opcao'; b.textContent = op;
    b.onclick = ()=>responder(i);
    box.appendChild(b);
  });
  const bot = document.getElementById('botQuiz'); bot.classList.add('falando');
  falar(q.q, ()=>bot.classList.remove('falando'));
  quizTempo = 10;
  document.getElementById('quizTimer').textContent = 'Tempo: 10 segundos';
  if (quizTimerId) clearInterval(quizTimerId);
  quizTimerId = setInterval(()=>{
    quizTempo--;
    document.getElementById('quizTimer').textContent = 'Tempo: ' + quizTempo + ' segundos';
    if (quizTempo <= 0){ clearInterval(quizTimerId); revelar(false, -1); }
  }, 1000);
}
function responder(i){
  if (!quizAtivo) return;
  clearInterval(quizTimerId);
  revelar(i === QUIZ[quizIdx].a, i);
}
function revelar(acertou, escolhido){
  const q = QUIZ[quizIdx];
  const certa = q.o[q.a];
  if (acertou){ quizPontos++; falar('Muito bem! A resposta certa é: ' + certa); }
  else { falar('A resposta certa é: ' + certa); }
  document.getElementById('quizStatus').textContent = (acertou ? '✅ Muito bem! ' : '❌ ') + 'A resposta certa é: ' + certa + ' — Pontos: ' + quizPontos;
  if (quizPontos === 50){ mostrarPremio('certificado'); }
  else if (quizPontos === 100){ mostrarPremio('diploma'); }
  quizIdx++;
  if (quizIdx % 10 === 0 && quizIdx > 0 && quizIdx < QUIZ.length){
    document.getElementById('quizStatus').textContent += ' 🎆 Parabéns! Você chegou a ' + quizIdx + ' perguntas!';
  }
  setTimeout(mostrarPergunta, 2500);
}
function fimQuiz(){
  quizAtivo=false;
  document.getElementById('quizStatus').textContent = 'Fim do quiz! Você fez ' + quizPontos + ' pontos de 100.';
  falar('Fim do quiz! Você fez ' + quizPontos + ' pontos de 100. Que Deus abençoe você!');
}
function mostrarPremio(kind){
  premioKind = kind;
  const nome = document.getElementById('quizNome').value.trim();
  const at = document.getElementById('quizAt').value.trim();
  const div = document.getElementById('premio');
  div.style.display='block';
  const titulo = kind==='certificado' ? 'CERTIFICADO — 50 perguntas certas' : 'DIPLOMA — 100 perguntas certas';
  const versiculo = kind==='certificado'
    ? '“Prossigo para o alvo, pelo prêmio da soberana vocação de Deus em Cristo Jesus.” — Filipenses 3:14'
    : '“Combati o bom combate, acabei a carreira, guardei a fé.” — 2 Timóteo 4:7';
  document.getElementById('premioTitulo').textContent = '🎉 ' + titulo;
  document.getElementById('premioTexto').textContent = 'Parabéns, ' + nome + '! Que Deus abençoe a sua vida e a sua família.';
  desenharPremio(kind, nome, at, titulo, versiculo);
  fetch('/api/quiz-result', {method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({name:nome, at:at, points:quizPontos, kind:kind})}).catch(()=>{});
  falar('Parabéns! Você ganhou ' + (kind==='certificado' ? 'o certificado' : 'o diploma') + '. Que Deus abençoe a sua vida!');
}
function desenharPremio(kind, nome, at, titulo, versiculo){
  const cv = document.getElementById('premioCanvas');
  const c = cv.getContext('2d');
  c.fillStyle='#fff8e1'; c.fillRect(0,0,1240,960);
  c.strokeStyle='#b5893c'; c.lineWidth=10; c.strokeRect(20,20,1200,920);
  c.strokeStyle='#c0392b'; c.lineWidth=3; c.strokeRect(40,40,1160,880);
  c.fillStyle='#1f4e79'; c.textAlign='center';
  c.font='bold 34px Georgia'; c.fillText('VARANDA GOSPEL • QUIZ BÍBLICO', 620, 110);
  c.fillStyle='#b5893c'; c.font='bold 64px Georgia'; c.fillText(kind==='certificado'?'CERTIFICADO':'DIPLOMA', 620, 200);
  c.fillStyle='#222'; c.font='28px Georgia';
  c.fillText('Com muita alegria, certificamos que', 620, 300);
  c.font='bold 52px Georgia'; c.fillText(nome, 620, 380);
  c.font='28px Georgia'; c.fillText('acertou ' + quizPontos + ' perguntas do Quiz Bíblico da Varanda Gospel.', 620, 450);
  if (at) c.fillText('Instagram: ' + at, 620, 500);
  c.font='italic 30px Georgia'; c.fillText(versiculo, 620, 600, 1100);
  c.font='bold 34px Georgia'; c.fillStyle='#c0392b';
  c.fillText('Parabéns! Que Deus abençoe a sua vida e a sua família.', 620, 720, 1100);
  c.fillStyle='#222'; c.font='26px Georgia';
  c.fillText(new Date().toLocaleDateString('pt-BR'), 620, 790);
  c.font='bold 30px Georgia'; c.fillText('Matheus Felipe', 620, 860);
  c.font='24px Georgia'; c.fillText('VARANDA GOSPEL', 620, 895);
}
function baixarPremio(){
  const cv = document.getElementById('premioCanvas');
  cv.toBlob(function(blob){
    if (!blob) return;
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = premioKind==='certificado' ? 'certificado-quiz-biblico-varanda-gospel.png' : 'diploma-quiz-biblico-varanda-gospel.png';
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(()=>URL.revokeObjectURL(url), 4000);
    alert('Imagem salva! Procure em Baixados / Downloads.');
  }, 'image/png');
}

// ---------- Painel do dono ----------
async function abrirPainel(){
  const code = document.getElementById('codigoDono').value.trim();
  const msg = document.getElementById('painelMsg');
  const dados = document.getElementById('painelDados');
  msg.textContent = 'Abrindo...';
  try{
    const r = await fetch('/api/owner?code=' + encodeURIComponent(code));
    const j = await r.json();
    if (!j.ok){ msg.textContent = j.error || 'Código incorreto.'; dados.textContent=''; return; }
    msg.textContent = 'Painel do dono — só você vê isto.';
    let txt = '👥 Visitas: ' + j.visits + '\\n';
    txt += '🏆 Certificados (50 pontos): ' + j.certificados.length + '\\n';
    j.certificados.forEach(x=>{ txt += ' - ' + x.name + ' (' + (x.at||'sem @') + ') — ' + new Date(x.date).toLocaleDateString('pt-BR') + '\\n'; });
    txt += '🎓 Diplomas (100 pontos): ' + j.diplomas.length + '\\n';
    j.diplomas.forEach(x=>{ txt += ' - ' + x.name + ' (' + (x.at||'sem @') + ') — ' + new Date(x.date).toLocaleDateString('pt-BR') + '\\n'; });
    dados.textContent = txt;
  }catch(e){ msg.textContent = 'Não consegui falar com o servidor.'; }
}
</script>
</body>
</html>
"""

out = (HTML
  .replace('__VERSES__', verses_html)
  .replace('__TOPICS__', topics_html)
  .replace('__BOOKS__', books_html)
  .replace('__PLACES__', places_html)
  .replace('__ANIM__', anim_html)
  .replace('__HYMNS__', hymns_html)
  .replace('__VERSES_JSON__', json.dumps(VERSES, ensure_ascii=False))
  .replace('__PLACES_JSON__', json.dumps(PLACES, ensure_ascii=False))
  .replace('__BOOKS_JSON__', json.dumps(BOOKS, ensure_ascii=False))
  .replace('__ANIM_JSON__', json.dumps([{"title": t, "pages": p} for t, d, p in ANIMATIONS], ensure_ascii=False))
  .replace('__HYMNS_JSON__', json.dumps([{"nome": n, "mel": m} for n, m in HYMNS], ensure_ascii=False))
  .replace('__QUIZ_JSON__', json.dumps(QUIZ, ensure_ascii=False)))

open('public/index.html', 'w', encoding='utf-8').write(out)
print('index.html:', len(out), 'bytes; quiz:', len(QUIZ), 'perguntas; lugares:', len(PLACES))
