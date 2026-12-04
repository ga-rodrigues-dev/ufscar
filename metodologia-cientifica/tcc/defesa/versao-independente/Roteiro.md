# Defesa | Testes intermitentes em integração contínua

**Gabriel Rodrigues da Silva · UFSCar · Desenvolvimento de Software**  
Sete slides. Meta de ensaio: **8min10s**; teto indicado pela disciplina: **10min**, seguido de até 10min de arguição. Os tempos são alvos, não uma medição. As falas são sugestões: adapte sobretudo a motivação e o aprendizado à sua experiência. Não é preciso decorar a string nem ler os números em sequência.

## 1 | Capa — 0:00–0:30

Imagine que uma mudança de código está pronta. O teste falha, a equipe roda o mesmo teste de novo e, desta vez, ele passa. O que a segunda execução nos diz? Que o teste passou daquela vez. Ela não explicou a primeira falha. Sou Gabriel Rodrigues da Silva. Meu TCC investiga o que os estudos empíricos dizem sobre esse problema nos processos de integração contínua.

## 2 | Oportunidade — 0:30–1:35

Na integração contínua, ou CI, os testes ajudam a equipe a decidir se pode integrar uma mudança. Se um mesmo teste passa e falha sem alteração no código, esse sinal perde valor. O exemplo na tela é ilustrativo: os resultados são diferentes, mas só por eles não sabemos se houve uma espera mal implementada, uma máquina lenta ou até um defeito real que só se manifesta às vezes.

Escolhi o tema pela experiência com a manutenção de testes automatizados em CI e pelo contato com testes de software na especialização. Minha pergunta foi: quais causas e estratégias de mitigação de testes intermitentes no contexto de integração contínua são relatadas em estudos empíricos? Para respondê-la, separei três coisas: de onde vem a falha, como as equipes reagem e que evidência existe de que essa reação funciona. Detectar um problema não é o mesmo que mitigá-lo.

## 3 | Método e seleção — 1:35–3:05

Conduzi uma revisão sistemática. Na Scopus, combinei expressões para testes ou builds intermitentes com termos de integração contínua. A busca cobriu título, resumo e palavras-chave, sem filtro de ano, área ou idioma. O critério decisivo foi o papel da CI: ela precisava ser o contexto dos dados, da aplicação de uma estratégia ou de uma pergunta específica do estudo. Uma menção na introdução não bastava.

Dos 89 registros, retirei três duplicatas ou versões preliminares. A triagem de títulos e resumos eliminou 58 dos 86 restantes. Entre os motivos estavam trabalhos dedicados só à detecção e trabalhos em que a intermitência era periférica. Dos 28 candidatos à leitura completa, 14 foram lidos na íntegra. Dois deles só mencionavam CI como motivação. Assim cheguei aos 12 incluídos. Na extração, registrei a causa, a estratégia e, separadamente, se ela havia sido avaliada, apenas observada ou somente recomendada.

## 4 | Causas — 3:05–5:00

Os 12 estudos foram publicados de 2020 a 2026. Seis investigam contextos industriais, cinco investigam projetos de código aberto e um combina um survey com desenvolvedores e análise do Stack Overflow. O gráfico conta estudos, não falhas. Um estudo pode contribuir para várias barras. Nos 12 aparece algum fator de ambiente; em seis, aparecem aspectos do próprio teste, como a preparação ou a limpeza do estado entre execuções. Em quatro há dependências externas; em um, fatores humanos ou de processo.

Dois resultados ajudam a interpretar a primeira barra. Silva e colegas variaram os recursos disponíveis em um experimento com 52 projetos. Dos 608 testes intermitentes detectados, 283 tiveram taxas de falha sensíveis à disponibilidade de recursos. É tentador concluir que basta aumentar a CPU. Mas Leinen e colegas acompanharam testes de interface no GitHub Actions e encontraram algo que complica essa explicação: entre as execuções dos testes intermitentes, as que falharam passaram, proporcionalmente, menos tempo no limite de CPU que as que passaram.

Os estudos não mediram a mesma coisa. O primeiro variou recursos; o segundo observou o uso de CPU durante a execução. Juntos, justificam investigar as condições da máquina, não comprar uma máquina maior a cada falha. As demais barras também importam: aumentar a CPU não corrige um teste que deixa dados para o próximo.

## 5 | Reexecutar pode liberar o build, mas tem custo alto — 5:00–5:45

Por que reexecutar é tão comum? No Travis CI, Durieux e colegas observaram que 46,77% dos builds reiniciados após falha ou erro passaram na nova execução. Isso ajuda a entender o atrativo da prática, mas não significa que quase metade dos testes foi corrigida. Em outro contexto, o SAP HANA, as reexecuções por falhas intermitentes consumiam 500 horas de computação por dia, só nos testes pré-submit da linha principal. São horas de máquina acumuladas, não horas de espera por pessoa.

## 6 | Só 5 dos 12 estudos avaliaram alguma estratégia — 5:45–7:05

Dos 12 estudos, só cinco avaliaram alguma mitigação. O slide traz um exemplo de cada situação. No Facebook, Ahlgren e colegas executaram os mesmos oito testes de duas formas durante três dias. No modo online, o grafo social podia mudar durante a execução; no modo offline, os testes usavam um snapshot, uma cópia fixa do grafo. Quatro dos oito testes apresentaram intermitência no modo online. No modo offline, nenhum dos oito apresentou intermitência no período observado. Isso mostra que a execução ficou mais estável naquele experimento, não que os dois modos revelem os mesmos defeitos.

Em contraste, esperar pela condição necessária em vez de usar um tempo fixo é uma correção que desenvolvedores relatam usar, mas nenhum estudo incluído mediu seu efeito em CI. E padronizar ambientes com contêineres aparece como recomendação em Xiao e colegas, o que é diferente de observar seu uso ou de avaliar seu resultado. Assim, a revisão não produz um ranking de soluções: ela mostra onde há medida de efeito, onde há relato de prática e onde há apenas uma hipótese razoável.

## 7 | Conclusão — 7:05–8:10

Todos os 12 estudos relatam fatores de ambiente. Seis também relatam causas no próprio teste, como esperar um tempo fixo por uma operação que nem sempre termina no mesmo prazo. Esses números descrevem os estudos, não a proporção de falhas. Só cinco estudos avaliaram alguma estratégia de mitigação. A busca foi feita apenas na Scopus, e o recorte de CI pode tornar as causas de ambiente mais visíveis. A reexecução foi a resposta mais comum: ela pode liberar o build, mas não identifica a causa nem demonstra correção.

Volto à pergunta do início: o que a segunda execução nos diz? Que o teste passou daquela vez. O que levo para o meu trabalho é uma mudança na ordem das ações: antes de reexecutar, guardo o registro da falha. Depois, comparo o ambiente e os dados de entrada. Assim, mesmo que o teste passe, ainda tenho o que investigar. Obrigado.

## Arguição | Respostas de apoio

- **Todo teste que passa na segunda tentativa é um falso alarme?** Não. A diferença é um indício de intermitência; o defeito pode estar no produto, no teste ou no ambiente. Um novo resultado não substitui o diagnóstico.
- **Por que Scopus? Como a string foi validada?** Foi a base escolhida para a revisão; a busca uniu sinônimos do fenômeno ao contexto de CI. Houve busca exploratória anterior no OpenAlex, e resumos dessa fonte apoiaram a triagem; registros exclusivos de lá não entraram no conjunto final. O protocolo não documenta validação formal de sensibilidade: não alegar cobertura exaustiva.
- **O que distinguiu inclusão de exclusão?** Estudos primários empíricos revisados por pares, com causas ou mitigação em CI. Na triagem: 2 fora do tema, 24 com tema periférico, 24 sem causa nem mitigação, 8 não primários empíricos. Os 2 excluídos na leitura completa não atenderam ao critério estrito de CI. Acesso aberto não foi critério.
- **Por que incluir um experimento fora de um pipeline de produção?** A regra também aceita uma pergunta específica sobre CI. O experimento de Silva et al. foi executado em um cluster, mas sua questão sobre custo dos recursos aborda o uso em CI. Isso não transforma o experimento em observação de CI industrial.
- **Quais foram as cinco avaliações?** Isolamento do estado externo (Ahlgren et al.); identificação do commit que introduziu a falha tolerante à intermitência (Henderson et al.); dimensionamento de recursos (Silva et al.); quarentena por ambiente (Hashemi et al.); reexecução após novo deploy do ambiente (Kumar). Elas não são cinco testes da mesma intervenção.
- **Então a infraestrutura causa a maioria das falhas?** Os dados não respondem isso. Doze estudos relatam fatores de ambiente; não há denominador comum de falhas, e as unidades variam entre teste, job e build. A síntese é qualitativa, sem proporção agregada.
- **A CPU no limite explica por que o teste falhou?** Não por si só. Nos testes intermitentes observados por Leinen et al., as execuções que falharam passaram, em média, 25% do seu tempo no limite de CPU; as que passaram, 34%. Esses percentuais medem uma fração do tempo de execução, não a probabilidade de falha.
- **O que poderia mudar a conclusão?** Uma busca em outras bases pode trazer estudos que avaliem correções no código do teste. Essa é uma lacuna **no conjunto incluído**, não necessariamente em toda a literatura.
- **Como você daria continuidade à pesquisa?** Compararia, em pipelines reais, corrigir o código do teste com apenas reexecutá-lo. A medida principal seria se a falha volta a ocorrer, não apenas se a próxima execução passa.

## Conferência antes do ensaio

- **Dados da revisão:** `metodologia-cientifica/tcc/tcc.md`, §§3.1 e 4.1–4.4, tabelas 2–4; `revisao/protocolo.md`, §§3, 4 e 8–10. As contagens refletem a versão disponível, não uma atualização da busca.
- **Fontes dos exemplos (páginas das versões lidas):** slide 4 e arguição — Silva et al., ficha 055, p. 6, DOI 10.1109/TSE.2024.3462251; Leinen et al., ficha 166, p. 4, DOI 10.1145/3643656.3643898. Slide 5 — Berndt et al., ficha 050, p. 2, DOI 10.1145/3674805.3695407; Durieux et al., ficha 017, pp. 4–5, DOI 10.1145/3379597.3387460. Slide 6 — Ahlgren et al., ficha 026, tabela II, p. 8, DOI 10.1109/ICSE-SEIP52600.2021.00023. Demais estratégias: tabela 4 do TCC.
- **Orientações consultadas:** `TemplateTCC-Alunos2026.pptx` (ordem e finalidade), `Parte6-DicasApresentacao2026.pdf` (pp. 4, 7, 10 e 12–14), `PerguntasRespostasDicas-2026.pdf` (perguntas 4 e 5) e `Parte1-AlinhamentosIniciais2026.pdf` (formato de pitch). Transcrições revisadas: `2026-09-18 1849 - Metodologia de Pesquisa - Aula 1.pt.md` [00:18:01]; `2026-10-30 - Metodologia de Pesquisa.pt.md` [00:48:35] e [00:58:02–01:00:52].
- **Ensaio:** ao chegar ao slide 5, procure estar perto de 5min. Se faltar tempo, encurte o segundo exemplo do slide 4; preserve a distinção entre custo e eficácia e o aprendizado profissional. Abra também o PDF antes da chamada e confirme no Moodle as instruções da sessão.












