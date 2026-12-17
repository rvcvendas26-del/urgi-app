import re,unicodedata
def sl(t): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',t.lower()).encode('ascii','ignore').decode()).strip('-')
# nome|prep|tipo|referencias   (tipos: c centro, r residencial, p predios, g galpoes, n condominios, s chacara e serra)
CID='''Barueri|em|n|a Castello Branco, Alphaville, Tamboré e a Linha 8 do trem
Biritiba Mirim|em|s|a Mogi-Salesópolis, as chácaras e a área de plantio
Caieiras|em|r|a Linha 7 do trem, Laranjeiras e a estrada velha de Campinas
Cajamar|em|g|a Anhanguera, Jordanésia, Polvilho e os centros de distribuição
Carapicuíba|em|r|o Rodoanel, a Linha 8 do trem, Vila Dirce e a Aldeia
Cotia|em|n|a Raposo Tavares, a Granja Viana e Caucaia do Alto
Diadema|em|g|a Imigrantes, Piraporinha, Eldorado e as indústrias
Embu das Artes|em|g|a Régis Bittencourt, o Rodoanel e o centro histórico
Embu-Guaçu|em|s|Cipó-Guaçu, as represas e os sítios
Ferraz de Vasconcelos|em|r|a Linha 11 do trem, a divisa com Poá e a Zona Leste
Francisco Morato|em|r|a Linha 7 do trem, os morros e as ruas de subida forte
Franco da Rocha|em|r|a Linha 7 do trem, o Juquery e a rodovia Tancredo Neves
Guararema|em|s|a Ayrton Senna, o Rio Paraíba e as chácaras
Itapecerica da Serra|em|s|a Régis Bittencourt, o Rodoanel e a área de mata
Itapevi|em|g|a Castello Branco, a Linha 8 do trem e os galpões
Jandira|em|r|a Linha 8 do trem e a Via Expressa Mauri Sebastião Barufi
Juquitiba|em|s|a Régis Bittencourt, a serra e as pousadas
Mairiporã|em|s|a Fernão Dias, Terra Preta, a Cantareira e a represa
Mauá|em|g|o Rodoanel, a Jacu-Pêssego, o polo petroquímico e a Linha 10 do trem
Osasco|em|p|a Avenida dos Autonomistas, a Castello Branco e o calçadão da Antônio Agu
Pirapora do Bom Jesus|em|s|a Estrada dos Romeiros e o Rio Tietê
Poá|em|r|a Linha 11 do trem, Calmon Viana e a Cidade Kemel
Ribeirão Pires|em|s|a Índio Tibiriçá, a Linha 10 do trem e Ouro Fino
Rio Grande da Serra|em|s|o fim da Linha 10 do trem e a estrada para Paranapiacaba
Salesópolis|em|s|a nascente do Tietê, as represas e a área rural
Santa Isabel|em|s|a Via Dutra, a Arthur Matheus e as chácaras
Santana de Parnaíba|em|n|Alphaville, a Fazendinha e o centro histórico
Santo André|em|p|a Avenida dos Estados, a Perimetral, a Linha 10 do trem e Paranapiacaba
São Bernardo do Campo|em|g|a Anchieta, a Imigrantes, as montadoras, Rudge Ramos e o Riacho Grande
São Caetano do Sul|em|p|a Avenida Goiás, a divisa com São Paulo e muitos prédios
São Lourenço da Serra|em|s|a Régis Bittencourt, a mata e os sítios
São Paulo|em|p|as marginais, o metrô e as cinco zonas da cidade
Suzano|em|g|a Índio Tibiriçá, a Linha 11 do trem, Palmeiras e as indústrias
Taboão da Serra|em|r|a Régis Bittencourt, a divisa com o Campo Limpo e o Pirajuçara
Vargem Grande Paulista|em|s|a Raposo Tavares, a Bunjiro Nakao e os condomínios'''
GUA='''Água Azul|na|s|as chácaras, a área de mata e as ruas de terra
Água Chata|na|g|a Dutra, os galpões novos e a divisa com Itaquaquecetuba
Aracília|em|g|a Dutra, as transportadoras e a Água Chata
Bela Vista|na|r|os morros, as casas geminadas e o acesso ao Cocaia
Bom Clima|no|p|a prefeitura, a Avenida Bom Clima e os prédios residenciais
Bonsucesso|em|g|a Dutra, o trevo de Bonsucesso e os galpões
Cabuçu|no|s|a mata da Cantareira, a Pedro de Souza Lopes e as chácaras
CECAP|no|p|o Parque Cecap, os prédios, o shopping e a Dutra
Centro|no|c|a Dom Pedro II, a Praça Getúlio Vargas e o comércio
Cocaia|em|r|a Avenida Brigadeiro Faria Lima e as casas com comércio na frente
Cumbica|em|g|o aeroporto, a Santos Dumont, a Dutra e centenas de galpões
Jardim Fortaleza|no|r|as ruas de subida, as casas em construção e a área de mata
Gopoúva|em|r|a Avenida Emílio Ribas, as casas antigas e o comércio
Haroldo Veloso|no|r|a região do São João e as vilas residenciais
Invernada|na|r|o acesso ao São João e ao aeroporto
Itapegica|no|g|a Dutra, as indústrias antigas e o shopping
Itaim|no|r|a região dos Pimentas e a várzea do Tietê
Jardim Vila Galvão|no|r|a divisa com a Zona Norte de São Paulo e o lago
Lavras|em|s|a área de mata, as chácaras e as ruas sem asfalto
Macedo|no|p|a Tiradentes, a Paulo Faccini e os prédios novos
Maia|no|p|o Bosque Maia, a Paulo Faccini e os prédios altos
Monte Carmelo|no|r|as ruas de subida, a Bela Vista e a Vila Barros
Morros|nos|r|as ladeiras, o acesso ao Cabuçu e as casas de dois andares
Paraventi|no|r|a Otávio Braga de Mesquita e as casas antigas
Picanço|no|r|a Timóteo Penteado, o comércio e as casas geminadas
Pimentas|nos|r|a Avenida Juscelino Kubitschek, o Cinturão Verde, o hospital e o comércio de rua
Ponte Grande|na|g|a Avenida Guarulhos, a Dutra e as indústrias
Porto da Igreja|no|g|a Dutra, a Ayrton Senna e as transportadoras
Presidente Dutra|no|r|a Papa João Paulo I, o comércio e os conjuntos
São João|no|r|a Avenida Coqueiral, o terminal São João e o Seródio
São Roque|no|r|o Parque Cecap e os acessos ao Macedo
Taboão|no|r|a Otávio Braga de Mesquita, o terminal Taboão e a pista do aeroporto
Torres Tibagy|em|r|o acesso à Vila Galvão e as ruas arborizadas
Tranquilidade|na|r|o Centro, a Gopoúva e as casas antigas
Vila Augusta|na|p|a Avenida Guarulhos, o comércio e os prédios novos
Vila Barros|na|r|a Otávio Braga de Mesquita e as casas de vila
Vila Galvão|na|p|a Avenida Sete de Setembro, o lago e a divisa com o Jaçanã
Vila Rio de Janeiro|na|r|a Avenida Salgado Filho e os conjuntos residenciais'''
SPO='''Alto de Pinheiros|no|n|a Praça Panamericana, as casas grandes e as ruas arborizadas|Oeste
Anhanguera|no|g|a rodovia Anhanguera, o Morro Doce e os galpões|Norte
Aricanduva|no|r|a Avenida Aricanduva, o shopping e as vilas|Leste
Artur Alvim|em|r|a estação de metrô, a Radial Leste e os conjuntos|Leste
Barra Funda|na|p|o terminal, a Marquês de São Vicente e os prédios novos|Oeste
Bela Vista|na|p|o Bixiga, a Paulista e os prédios antigos|Centro
Belém|no|g|o Belenzinho, a Celso Garcia e as fábricas antigas|Leste
Bom Retiro|no|c|a José Paulino, as confecções e a Estação da Luz|Centro
Brasilândia|na|r|as ladeiras, a Cantareira e as casas de laje|Norte
Brás|no|c|a Rua Oriente, a Bresser, as lojas e os depósitos|Centro
Butantã|no|r|a USP, a Corifeu e o metrô|Oeste
Cachoeirinha|na|r|a Inajar de Souza, o terminal e o hospital|Norte
Cambuci|no|g|a Lins de Vasconcelos, as oficinas e os sobrados antigos|Centro
Campo Belo|no|p|a Vereador José Diniz, a Água Espraiada e os prédios|Sul
Campo Grande|no|p|a Avenida Interlagos, o Jurubatuba e os condomínios|Sul
Campo Limpo|no|r|a Estrada do Campo Limpo, o terminal e o metrô|Sul
Cangaíba|no|r|a Avenida Cangaíba, o Engenheiro Goulart e os sobrados|Leste
Capão Redondo|no|r|a Estrada de Itapecerica, o metrô e o comércio de rua|Sul
Carrão|no|p|a Conselheiro Carrão, a Vila Carrão e o metrô|Leste
Casa Verde|na|r|a Braz Leme, a marginal e os sobrados|Norte
Cidade Ademar|na|r|a Cupecê, a divisa com Diadema e as vilas|Sul
Cidade Dutra|na|r|o autódromo, a represa e a Teotônio Vilela|Sul
Cidade Líder|na|r|a Itaquera, a Jacu-Pêssego e as casas geminadas|Leste
Cidade Tiradentes|na|r|os conjuntos da Cohab, o terminal e a mata|Leste
Consolação|na|p|a Rua Augusta, Higienópolis e os prédios antigos|Centro
Cursino|no|r|a Avenida do Cursino, o Jardim da Saúde e o zoológico|Sul
Ermelino Matarazzo|em|r|a São Miguel, a Paranaguá e a USP Leste|Leste
Freguesia do Ó|na|r|o Largo da Matriz, a marginal e a Edgar Facó|Norte
Grajaú|no|r|a Belmira Marin, o terminal e a represa Billings|Sul
Guaianases|em|r|a Linha 11 do trem, a Salvador Gianetti e as ladeiras|Leste
Iguatemi|no|r|a Ragueb Chohfi e o Jardim Iguatemi|Leste
Ipiranga|no|p|a Nazaré, o Museu, a Anchieta e os sobrados|Sul
Itaim Bibi|no|p|a Faria Lima, a Berrini e os prédios comerciais|Oeste
Itaim Paulista|no|r|a Marechal Tito, a Linha 12 do trem e a divisa com Itaquá|Leste
Itaquera|em|r|a Radial Leste, a arena, o metrô e o Parque do Carmo|Leste
Jabaquara|no|p|o terminal, a Imigrantes e Congonhas|Sul
Jaguara|na|g|a Anhanguera, a marginal e os galpões|Oeste
Jaguaré|no|g|a Presidente Altino, o Ceagesp e as indústrias|Oeste
Jaraguá|no|r|o Pico do Jaraguá, a Linha 7 do trem e os condomínios novos|Norte
Jardim Helena|no|r|a várzea do Tietê, a Linha 12 do trem e as ruas baixas|Leste
Jardim Paulista|no|p|a Rebouças, a Nove de Julho e os prédios altos|Oeste
Jardim São Luís|no|r|a Estrada de Itapecerica, o Centro Empresarial e a M'Boi Mirim|Sul
Jardim Ângela|no|r|a M'Boi Mirim, a Guarapiranga e o terminal|Sul
Jaçanã|no|r|a Guapira, a Fernão Dias e a divisa com Guarulhos|Norte
José Bonifácio|em|r|a Cohab 2, a Jacu-Pêssego e a Linha 11 do trem|Leste
Lajeado|no|r|a Guaianases e as ruas de subida|Leste
Lapa|na|c|a Doze de Outubro, o mercado, a Linha 7 e a Linha 8 do trem|Oeste
Liberdade|na|p|a Praça da Liberdade, o Glicério e os prédios antigos|Centro
Limão|no|g|a marginal, a Deputado Emílio Carlos e as gráficas|Norte
Mandaqui|no|p|a Voluntários da Pátria, o hospital e o Horto|Norte
Moema|em|p|a Ibirapuera, o parque e os prédios altos|Sul
Mooca|na|p|a Paes de Barros, a Radial, as fábricas antigas e os prédios novos|Leste
Morumbi|no|n|a Giovanni Gronchi, o estádio e os condomínios|Oeste
Parelheiros|em|s|a Sadamu Inoue, os sítios e a área de manancial|Sul
Pari|no|c|a Feirinha, o Canindé e os depósitos|Centro
Parque do Carmo|no|r|o parque, a Afonso de Sampaio e Sousa e as casas|Leste
Pedreira|na|r|a represa Billings, a Alvarenga e as vilas|Sul
Penha|na|r|a Radial, o largo, a Amador Bueno e o metrô|Leste
Perdizes|em|p|a Sumaré, a PUC, o Allianz Parque e os prédios|Oeste
Perus|em|r|a Linha 7 do trem, o Rodoanel e a Bandeirantes|Norte
Pinheiros|em|p|o Largo da Batata, a Teodoro Sampaio e a marginal|Oeste
Pirituba|em|r|a Raimundo Pereira de Magalhães, a Linha 7 do trem e os condomínios|Norte
Ponte Rasa|na|r|a São Miguel, a Águia de Haia e os sobrados|Leste
Raposo Tavares|na|r|a rodovia, o Jardim João XXIII e a divisa com Osasco|Oeste
República|na|p|a Praça da República, a São João e os prédios antigos|Centro
Rio Pequeno|no|r|a Corifeu, a Politécnica e os sobrados|Oeste
Sacomã|no|r|a Anchieta, Heliópolis, o terminal e o metrô|Sul
Santa Cecília|em|p|a Angélica, o Minhocão e os prédios antigos|Centro
Santana|em|p|a Voluntários da Pátria, a Cruzeiro do Sul e o metrô|Norte
Santo Amaro|em|g|o Largo Treze, a João Dias, a marginal e as indústrias|Sul
Sapopemba|em|r|a Avenida Sapopemba, o monotrilho e a divisa com Santo André|Leste
Saúde|na|p|a Jabaquara, a Praça da Árvore e o metrô|Sul
Socorro|no|g|a represa Guarapiranga, a Robert Kennedy e as indústrias|Sul
São Domingos|no|r|a Anhanguera, a Mutinga e as casas com jardim|Norte
São Lucas|em|r|a Anhaia Mello, o monotrilho e as vilas|Leste
São Mateus|em|r|a Mateo Bei, o terminal e o monotrilho|Leste
São Miguel Paulista|em|r|a Marechal Tito, a Nordestina e a Linha 12 do trem|Leste
São Rafael|em|g|a Sapopemba, a divisa com Mauá e os galpões|Leste
Sé|na|c|a catedral, a 25 de Março e os prédios comerciais antigos|Centro
Tatuapé|no|p|a Radial, o Anália Franco, o metrô e os prédios altos|Leste
Tremembé|no|s|a Cantareira, o Horto e as casas em área verde|Norte
Tucuruvi|no|p|a Avenida Tucuruvi, o metrô e os prédios novos|Norte
Vila Andrade|na|n|o Panamby, Paraisópolis e os condomínios|Sul
Vila Curuçá|na|r|a Marechal Tito, a Nordestina e as vilas|Leste
Vila Formosa|na|r|a Doutor Eduardo Cotching, o Anália Franco e os sobrados|Leste
Vila Guilherme|na|g|a Fernão Dias, o Center Norte e as transportadoras|Norte
Vila Jacuí|na|r|a Jacu-Pêssego, o parque e a São Miguel|Leste
Vila Leopoldina|na|p|o Ceagesp, a marginal e os prédios novos|Oeste
Vila Maria|na|g|a Guilherme Cotching, a Dutra e as transportadoras|Norte
Vila Mariana|na|p|a Domingos de Morais, o metrô e os prédios|Sul
Vila Matilde|na|r|a Radial, o metrô e as casas de vila|Leste
Vila Medeiros|na|r|a Fernão Dias, o Jardim Brasil e a Edu Chaves|Norte
Vila Prudente|na|p|a Anhaia Mello, o metrô e os sobrados|Leste
Vila Sônia|na|p|a Francisco Morato, o metrô e os condomínios|Oeste
Água Rasa|na|r|a Álvaro Ramos, a Regente Feijó e os sobrados|Leste'''
# servico x tipo: o que muda ali
T={
'desentupidora':{'c':'No comércio de centro, o problema costuma ser banheiro de muito uso e cozinha de restaurante. O melhor é atender antes de abrir ou depois de fechar, e avisar se o prédio é antigo.','r':'Em casa, quase sempre é pia com gordura, ralo com cabelo ou a caixa de gordura esquecida no quintal. Saber onde fica a caixa de inspeção adianta o serviço.','p':'Em prédio, a dúvida é se o entupimento está no apartamento ou na coluna. O técnico mostra onde está, e isso define se a conta é do morador ou do condomínio.','g':'Em galpão e indústria, os pedidos são de refeitório, vestiário e rede longa até a rua. Diga o diâmetro do cano, se souber, e a regra de entrada na portaria.','n':'Em condomínio de casas, a tubulação até a rua é comprida e tem várias caixas no caminho. Deixe o nome do técnico na portaria.','s':'Em chácara e área sem rede, o esgoto vai para a fossa. Se tudo desce devagar ao mesmo tempo, ela pode estar cheia, e isso pede caminhão, não cabo.'},
'chaveiro':{'c':'No centro, porta de aço e fechadura de loja são os casos mais comuns. Tenha um documento que ligue você ao ponto comercial.','r':'Em casa, o mais comum é a porta que bateu e o portão de ferro que travou com a chuva. Deixe um vizinho de testemunha se o documento ficou lá dentro.','p':'Em prédio, avise o porteiro. Ele confirma que você mora ali e libera a entrada do chaveiro sem demora.','g':'Em empresa, é comum trocar o segredo de várias portas no mesmo dia, depois de troca de equipe. Liste as portas e quantas cópias precisa.','n':'Em condomínio, libere o nome do chaveiro na portaria. Fechadura eletrônica e tetra pedem ferramenta própria, então mande foto.','s':'Em sítio, cadeado e fechadura externa enferrujam e travam. Mande a localização do mapa, porque o endereço nem sempre aparece certo.'},
'borracheiro':{'c':'No centro, parar na rua é difícil. Se der, entre em um estacionamento antes de chamar e informe o andar.','r':'Em bairro residencial, muita gente descobre o pneu murcho de manhã, na garagem. Dá para consertar ali mesmo, sem levar o carro.','p':'Em prédio, informe a vaga e o subsolo, e avise a portaria. O conserto é feito na própria garagem, se houver espaço.','g':'Em área de galpão, parafuso e sucata na pista furam muito pneu, e há bastante caminhão. Diga a medida e a posição do pneu.','n':'Em condomínio, o borracheiro precisa do nome na portaria. Se a roda for de liga e tiver parafuso antifurto, separe o segredo.','s':'Em estrada de terra, pedra e espinho são os vilões. Pare em lugar firme e mande a localização do mapa.'},
'guincho':{'c':'No centro, há rua com restrição de horário e de caminhão. Diga o ponto exato para o guincho escolher por onde entrar.','r':'Em bairro residencial, confira se a rua é estreita ou sem saída. Uma foto evita mandar um caminhão grande demais.','p':'Em prédio, a altura da garagem decide o tipo de guincho. Ela costuma estar na placa da entrada.','g':'Em área industrial, o acesso é largo e cabe plataforma grande, o que ajuda com van e utilitário. Informe o peso se o veículo estiver carregado.','n':'Em condomínio, deixe a entrada do caminhão autorizada. Se houver ladeira, diga se o freio de mão segura.','s':'Em estrada de serra, pare em recuo e nunca em curva. O valor considera a distância, então mande origem e destino exatos.'},
'cacamba':{'c':'No centro, quase não há vaga e a entrega tem horário. Reforma de loja costuma precisar de retirada rápida.','r':'Em bairro de casas, a caçamba fica na rua, na frente do imóvel, sem tampar garagem do vizinho. Guarde a vaga na véspera.','p':'Em prédio, o condomínio costuma ter regra para entulho e elevador. Combine com o síndico antes de marcar.','g':'Em galpão, a caçamba fica no pátio e dá para programar as trocas. Diga o volume por semana.','n':'Em condomínio, a associação define lugar, dia e horário de obra. Peça a regra antes de agendar.','s':'Em sítio, o caminhão precisa de chão firme e espaço para virar. Conte se a estrada é de terra e se choveu.'},
'dedetizacao':{'c':'No comércio, a vigilância pede o comprovante do serviço. Marque para o horário em que a loja está fechada.','r':'Em casa, barata de esgoto entra pelo ralo e rato vem do quintal ou do terreno ao lado. Vedar a entrada é metade do resultado.','p':'Em prédio, tratar só um apartamento às vezes não segura, porque a praga anda pela coluna e pelo shaft. Fale com o síndico.','g':'Em galpão, papelão e comida atraem rato e barata. O controle precisa ser contínuo, com registro para auditoria.','n':'Em condomínio com área verde, aparecem mais formiga cortadeira, cupim e escorpião. Combine com os vizinhos de muro.','s':'Perto da mata, escorpião, cupim e rato são os mais comuns. Telha, lenha e entulho empilhados servem de abrigo.'}}
def le(t,fam):
    r=[]
    for l in t.split('\n'):
        a=l.split('|'); r.append(dict(n=a[0],p=a[1],t=a[2],ref=a[3],z=a[4] if len(a)>4 else '',f=fam))
    return r
LUG=le(CID,'c')+le(GUA,'g')+le(SPO,'s')
for x in LUG: x['s']=sl(x['n'])+{'c':'','g':'-guarulhos','s':'-sp'}[x['f']]
