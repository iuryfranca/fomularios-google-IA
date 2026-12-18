from forms_defaults import DRIVE_FOLDER_NAME, build_choice_question, create_quiz_form

QUIZ_QUESTIONS = [
    {
        "title": "No exemplo do guarda-chuva, o que você faz se não estiver chovendo?",
        "options": [
            "Não leva o guarda-chuva",
            "Leva o guarda-chuva mesmo assim",
            "Espera começar a chover",
            "Pergunta ao computador",
        ],
        "correct": "Não leva o guarda-chuva",
        "points": 2,
        "when_wrong": "Se não estiver chovendo, você não leva o guarda-chuva: a ação depende da condição.",
    },
    {
        "title": "No exemplo de preparar um lanche, qual é o último passo?",
        "options": [
            "Comer o pão",
            "Abrir o armário",
            "Pegar a manteiga",
            "Passar a manteiga no pão",
        ],
        "correct": "Comer o pão",
        "points": 2,
        "when_wrong": "Na rotina do lanche, o último passo é comer o pão.",
    },
    {
        "title": "No exemplo do lanche, qual passo vem logo depois de pegar o pão?",
        "options": [
            "Pegar a manteiga",
            "Comer o pão",
            "Colocar o pão no prato",
            "Abrir o armário",
        ],
        "correct": "Pegar a manteiga",
        "points": 2,
        "when_wrong": "Depois de pegar o pão, o passo seguinte é pegar a manteiga.",
    },
    {
        "title": "Quantos passos tem a rotina do lanche na apostila?",
        "options": ["6 passos", "3 passos", "10 passos", "2 passos"],
        "correct": "6 passos",
        "points": 2,
        "when_wrong": "A rotina do lanche tem 6 passos, do armário até comer o pão.",
    },
    {
        "title": "Segundo a apostila, aprender a pensar como programador ajuda a:",
        "options": [
            "Resolver problemas de forma clara",
            "Instalar programas mais rápido",
            "Dispensar o uso do computador",
            "Escolher a cor dos sites",
        ],
        "correct": "Resolver problemas de forma clara",
        "points": 2,
        "when_wrong": "Pensar como programador ajuda a resolver problemas de forma clara, planejar códigos e evitar erros.",
    },
    {
        "title": "Para qual finalidade a apostila diz que algumas linguagens são excelentes?",
        "options": [
            "Análise de dados ou automação de tarefas",
            "Desenhar logotipos",
            "Editar vídeos",
            "Montar computadores",
        ],
        "correct": "Análise de dados ou automação de tarefas",
        "points": 2,
        "when_wrong": "Algumas linguagens são melhores para jogos, outras para celular e outras para análise de dados ou automação de tarefas.",
    },
    {
        "title": "Em que ano surgiu a linguagem Cobol?",
        "options": ["1959", "1957", "1972", "1995"],
        "correct": "1959",
        "points": 2,
        "when_wrong": "O Cobol surgiu em 1959; o Fortran, em 1957.",
    },
    {
        "title": "Na estrutura básica de um pseudocódigo, o que vem logo depois de \"declarar variáveis\"?",
        "options": [
            "ler dados",
            "mostrar resultado",
            "fim",
            "processar dados",
        ],
        "correct": "ler dados",
        "points": 2,
        "when_wrong": "A ordem é: início, declarar variáveis, ler dados, processar dados, mostrar resultado e fim.",
    },
    {
        "title": "Com qual objetivo o JavaScript surgiu?",
        "options": [
            "Tornar os sites mais dinâmicos e interativos",
            "Substituir o HTML",
            "Criar sistemas operacionais",
            "Gerenciar bancos de dados",
        ],
        "correct": "Tornar os sites mais dinâmicos e interativos",
        "points": 2,
        "when_wrong": "O JavaScript surgiu para tornar os sites mais dinâmicos e interativos.",
    },
    {
        "title": "Qual alternativa lista navegadores em que o JavaScript funciona, segundo a apostila?",
        "options": [
            "Google Chrome, Firefox, Edge e Safari",
            "Word, Excel e PowerPoint",
            "Photoshop e Illustrator",
            "Windows, Linux e Android",
        ],
        "correct": "Google Chrome, Firefox, Edge e Safari",
        "points": 2,
        "when_wrong": "O JavaScript funciona em praticamente todos os navegadores modernos, como Chrome, Firefox, Edge e Safari.",
    },
    {
        "title": "Com o JavaScript, é possível atualizar conteúdos sem:",
        "options": [
            "Recarregar a página",
            "Usar um navegador",
            "Ter conexão com a internet",
            "Escrever nenhum código",
        ],
        "correct": "Recarregar a página",
        "points": 2,
        "when_wrong": "O JavaScript permite atualizar conteúdos sem recarregar a página.",
    },
    {
        "title": "Quais rankings a apostila cita para falar das linguagens mais usadas?",
        "options": [
            "TIOBE Index e Stack Overflow Developer Survey",
            "Ranking do Google e do YouTube",
            "Top 10 do Netflix",
            "Índice Bovespa",
        ],
        "correct": "TIOBE Index e Stack Overflow Developer Survey",
        "points": 2,
        "when_wrong": "A apostila cita o TIOBE Index e o Stack Overflow Developer Survey.",
    },
    {
        "title": "Segundo os rankings, o JavaScript é utilizado principalmente em quê?",
        "options": [
            "Desenvolvimento web e interatividade em sites",
            "Ciência de dados e inteligência artificial",
            "Sistemas operacionais e robótica",
            "Gerenciamento de bancos de dados",
        ],
        "correct": "Desenvolvimento web e interatividade em sites",
        "points": 2,
        "when_wrong": "O JavaScript é usado principalmente no desenvolvimento web e na criação de interatividade em sites.",
    },
    {
        "title": "A apostila compara aprender JavaScript a qual atividade?",
        "options": [
            "Aprender a tocar violão",
            "Aprender a nadar",
            "Montar um quebra-cabeça",
            "Preparar um lanche",
        ],
        "correct": "Aprender a tocar violão",
        "points": 2,
        "when_wrong": "Aprender JavaScript é como aprender a tocar o violão da programação: versátil, acessível e abre portas para muitos estilos.",
    },
    {
        "title": "Quais linguagens de baixo nível são usadas em sistemas operacionais, jogos e robótica?",
        "options": [
            "C e C++",
            "PHP e SQL",
            "HTML e CSS",
            "Python e TypeScript",
        ],
        "correct": "C e C++",
        "points": 2,
        "when_wrong": "C e C++ são linguagens de baixo nível usadas em sistemas operacionais, jogos e robótica.",
    },
    {
        "title": "O pseudocódigo é como se fosse um:",
        "options": [
            "Rascunho do nosso código",
            "Programa já pronto para rodar",
            "Erro de digitação",
            "Site publicado",
        ],
        "correct": "Rascunho do nosso código",
        "points": 2,
        "when_wrong": "O pseudocódigo é um rascunho do código: imita o raciocínio lógico sem regras rígidas de sintaxe.",
    },
    {
        "title": "Qual é o endereço da plataforma Portugol Webstudio indicado na apostila?",
        "options": [
            "https://portugol.dev/",
            "https://google.com/",
            "https://youtube.com/",
            "https://wikipedia.org/",
        ],
        "correct": "https://portugol.dev/",
        "points": 2,
        "when_wrong": "O Portugol Webstudio fica em https://portugol.dev/.",
    },
    {
        "title": "Na comparação da apostila, o computador se parece com um robô que:",
        "options": [
            "Só obedece ordens claras, diretas e passo a passo",
            "Adivinha o que queremos",
            "Corrige qualquer erro sozinho",
            "Entende ordens confusas",
        ],
        "correct": "Só obedece ordens claras, diretas e passo a passo",
        "points": 2,
        "when_wrong": "O robô só obedece ordens claras, diretas e passo a passo, por isso precisamos organizar nossa lógica com clareza.",
    },
    {
        "title": "Nos exemplos em Portugol, dentro de qual função fica o código do programa?",
        "options": ["funcao inicio()", "funcao fim()", "funcao leia()", "funcao limpa()"],
        "correct": "funcao inicio()",
        "points": 2,
        "when_wrong": "Os exemplos têm o código dentro de funcao inicio(), dentro de programa.",
    },
    {
        "title": "Qual mensagem o primeiro exemplo em Portugol mostra na tela?",
        "options": [
            "Bom dia, aluno!",
            "Olá, mundo!",
            "Você é maior de idade",
            "Digite seu nome:",
        ],
        "correct": "Bom dia, aluno!",
        "points": 2,
        "when_wrong": "O Exemplo 1 mostra a mensagem \"Bom dia, aluno!\" com escreva.",
    },
    {
        "title": "No exemplo da saudação, se a pessoa digitar \"nay\", o que o programa exibe?",
        "options": ["Olá nay", "Digite seu nome: ", "Bom dia, aluno!", "nay X 1 = nay"],
        "correct": "Olá nay",
        "points": 2,
        "when_wrong": "O programa lê o nome com leia e exibe a saudação \"Olá\" seguida do nome digitado.",
    },
    {
        "title": "No exemplo da idade em Portugol, qual é o tipo das variáveis menor e idade?",
        "options": ["inteiro", "cadeia", "texto", "limpa"],
        "correct": "inteiro",
        "points": 2,
        "when_wrong": "As variáveis menor e idade são declaradas como inteiro, pois guardam números.",
    },
    {
        "title": "Qual é a condição do se no exemplo da idade em Portugol?",
        "options": ["idade < 18", "idade > 100", "idade == 0", "idade = nome"],
        "correct": "idade < 18",
        "points": 2,
        "when_wrong": "A condição é idade < 18: se for verdadeira, mostra \"Você é menor de idade\"; senão, \"Você é maior de idade\".",
    },
    {
        "title": "No exemplo da tabuada, qual operação calcula o resultado?",
        "options": [
            "numero * contador",
            "numero + contador",
            "numero - contador",
            "numero / contador",
        ],
        "correct": "numero * contador",
        "points": 2,
        "when_wrong": "O resultado é calculado multiplicando: resultado = numero * contador.",
    },
    {
        "title": "Na tabuada do 9 mostrada na apostila, qual é o resultado de 9 X 4?",
        "options": ["36", "27", "45", "54"],
        "correct": "36",
        "points": 2,
        "when_wrong": "Na tabuada do 9, 9 X 4 = 36.",
    },
    {
        "title": "Segundo a apostila, os computadores precisam que tudo seja:",
        "options": [
            "Explicado de forma clara, passo a passo",
            "Escrito em português",
            "Digitado em letras maiúsculas",
            "Resolvido por outra pessoa",
        ],
        "correct": "Explicado de forma clara, passo a passo",
        "points": 2,
        "when_wrong": "Diferente de nós, os computadores precisam que tudo seja explicado de forma clara, passo a passo, sem espaço para dúvidas.",
    },
    {
        "title": "A lógica sustenta qualquer programa. Qual alternativa lista exemplos citados na apostila?",
        "options": [
            "Um jogo, um aplicativo de celular ou uma página na internet",
            "Apenas jogos de computador",
            "Apenas planilhas",
            "Apenas sistemas bancários",
        ],
        "correct": "Um jogo, um aplicativo de celular ou uma página na internet",
        "points": 2,
        "when_wrong": "A lógica é o que sustenta qualquer programa, seja um jogo, um aplicativo de celular ou uma página na internet.",
    },
    {
        "title": "Aprender lógica ajuda a planejar o quê antes de escrever?",
        "options": [
            "Nossos códigos",
            "Nossas férias",
            "As cores do computador",
            "O nome do usuário",
        ],
        "correct": "Nossos códigos",
        "points": 2,
        "when_wrong": "Pensar como programador permite planejar nossos códigos antes de escrever.",
    },
    {
        "title": "Pensar como programador permite prever o quê?",
        "options": [
            "O que o computador fará com base nas nossas instruções",
            "O preço dos computadores",
            "A velocidade da internet",
            "O clima da semana",
        ],
        "correct": "O que o computador fará com base nas nossas instruções",
        "points": 2,
        "when_wrong": "Com lógica, conseguimos prever o que o computador fará com base nas nossas instruções.",
    },
    {
        "title": "Aprender lógica ajuda a evitar erros comuns causados por quê?",
        "options": [
            "Falta de organização",
            "Falta de energia elétrica",
            "Falta de internet",
            "Excesso de memória",
        ],
        "correct": "Falta de organização",
        "points": 2,
        "when_wrong": "A lógica ajuda a evitar erros comuns por falta de organização.",
    },
    {
        "title": "Como a apostila chama a estrutura própria de cada linguagem de programação?",
        "options": ["Sintaxe", "Pseudocódigo", "Algoritmo", "Navegador"],
        "correct": "Sintaxe",
        "points": 2,
        "when_wrong": "Cada linguagem tem sua própria estrutura, chamada sintaxe.",
    },
    {
        "title": "Assim como os seres humanos usam idiomas para se comunicar, os computadores usam:",
        "options": [
            "Linguagens de programação",
            "Gestos e desenhos",
            "Mensagens de voz",
            "Fotografias",
        ],
        "correct": "Linguagens de programação",
        "points": 2,
        "when_wrong": "Os computadores precisam de uma forma específica de comunicação: a linguagem de programação.",
    },
    {
        "title": "Em que século surgiram as primeiras linguagens de programação?",
        "options": ["Século XX", "Século XV", "Século XVIII", "Século XXI"],
        "correct": "Século XX",
        "points": 2,
        "when_wrong": "As primeiras linguagens, como Fortran e Cobol, surgiram ainda no século XX.",
    },
    {
        "title": "Em que ano surgiu a linguagem Fortran?",
        "options": ["1957", "1959", "1972", "1991"],
        "correct": "1957",
        "points": 2,
        "when_wrong": "O Fortran surgiu em 1957 e o Cobol em 1959.",
    },
    {
        "title": "Em qual empresa Brendan Eich trabalhava quando criou o JavaScript?",
        "options": ["Netscape", "Microsoft", "Google", "Apple"],
        "correct": "Netscape",
        "points": 2,
        "when_wrong": "Brendan Eich criou o JavaScript enquanto trabalhava na Netscape.",
    },
    {
        "title": "Além de menus e animações, o que o JavaScript permite criar diretamente no navegador?",
        "options": [
            "Jogos e aplicativos",
            "Sistemas operacionais",
            "Computadores novos",
            "Bancos de dados físicos",
        ],
        "correct": "Jogos e aplicativos",
        "points": 2,
        "when_wrong": "Com o JavaScript é possível criar jogos e aplicativos diretamente no navegador.",
    },
    {
        "title": "Hoje em dia, o JavaScript é essencial para qual área?",
        "options": [
            "Desenvolvimento Web",
            "Montagem de computadores",
            "Edição de vídeos",
            "Design de embalagens",
        ],
        "correct": "Desenvolvimento Web",
        "points": 2,
        "when_wrong": "O JavaScript é uma das linguagens mais utilizadas do mundo e é essencial para o Desenvolvimento Web.",
    },
    {
        "title": "O que significa dizer que o JavaScript não precisa de instalação?",
        "options": [
            "Dá para escrever e testar código diretamente no navegador",
            "Ele já vem escrito nos sites",
            "Ele só funciona sem internet",
            "Ele é instalado sozinho no celular",
        ],
        "correct": "Dá para escrever e testar código diretamente no navegador",
        "points": 2,
        "when_wrong": "Não precisa de instalação porque você escreve e testa código direto no navegador, sem programas complicados.",
    },
    {
        "title": "Segundo a apostila, com o JavaScript podemos programar desde o comportamento de quê?",
        "options": [
            "Dos botões até o funcionamento de sistemas mais avançados",
            "Das impressoras até as TVs",
            "Dos teclados até os mouses",
            "Das fontes até as cores",
        ],
        "correct": "Dos botões até o funcionamento de sistemas mais avançados",
        "points": 2,
        "when_wrong": "O JavaScript é usado do início ao fim do site: do comportamento dos botões a sistemas mais avançados.",
    },
    {
        "title": "Por que a apostila diz que o JavaScript é fácil de começar?",
        "options": [
            "Podemos escrever nosso primeiro programa em minutos",
            "Ele não tem nenhuma regra",
            "Ele escreve o código sozinho",
            "Ele dispensa o computador",
        ],
        "correct": "Podemos escrever nosso primeiro programa em minutos",
        "points": 2,
        "when_wrong": "O JavaScript é fácil de começar: dá para escrever o primeiro programa em minutos.",
    },
    {
        "title": "Por que a apostila diz que o JavaScript é muito poderoso?",
        "options": [
            "Permite criar desde páginas simples até jogos, sistemas e aplicativos completos",
            "Só serve para páginas simples",
            "Substitui todas as outras linguagens",
            "Dispensa o navegador",
        ],
        "correct": "Permite criar desde páginas simples até jogos, sistemas e aplicativos completos",
        "points": 2,
        "when_wrong": "O JavaScript permite criar desde páginas simples até jogos, sistemas e aplicativos completos.",
    },
    {
        "title": "Qual estrutura é usada no Exemplo 3 em Portugol (idade)?",
        "options": [
            "Decisão (condicional)",
            "Repetição (laço)",
            "Apenas entrada de dados",
            "Apenas saída de dados",
        ],
        "correct": "Decisão (condicional)",
        "points": 2,
        "when_wrong": "O Exemplo 3 usa decisão (condicional), com se e senao; o Exemplo 4 usa repetição (laço).",
    },
    {
        "title": "Qual vantagem do pseudocódigo está ligada a falar com outras pessoas?",
        "options": [
            "Facilita a explicação para outras pessoas",
            "Traduz o código para inglês",
            "Faz o programa rodar sozinho",
            "Dispensa reuniões",
        ],
        "correct": "Facilita a explicação para outras pessoas",
        "points": 2,
        "when_wrong": "O pseudocódigo ajuda a planejar, reduz erros, facilita a explicação para outras pessoas e desenvolve o pensamento lógico.",
    },
    {
        "title": "Qual vantagem do pseudocódigo está ligada ao raciocínio?",
        "options": [
            "Desenvolve o pensamento lógico",
            "Elimina a necessidade de pensar",
            "Deixa o código mais colorido",
            "Aumenta a memória do computador",
        ],
        "correct": "Desenvolve o pensamento lógico",
        "points": 2,
        "when_wrong": "Uma das vantagens do pseudocódigo é desenvolver o pensamento lógico.",
    },
    {
        "title": "Por que o Portugol Webstudio é indicado para praticar?",
        "options": [
            "É gratuito, online e não precisa instalar nenhum programa",
            "É pago e precisa de instalação",
            "Só funciona sem internet",
            "É usado apenas por profissionais",
        ],
        "correct": "É gratuito, online e não precisa instalar nenhum programa",
        "points": 2,
        "when_wrong": "O Portugol Webstudio é uma plataforma online gratuita e fácil de usar, sem precisar instalar nada.",
    },
    {
        "title": "No pseudocódigo com decisão, qual é o primeiro passo dentro do início?",
        "options": [
            "ler a idade do usuário",
            "mostrar \"Você é maior de idade\"",
            "senão",
            "fim",
        ],
        "correct": "ler a idade do usuário",
        "points": 2,
        "when_wrong": "O pseudocódigo começa com início e, em seguida, lê a idade do usuário para só então decidir.",
    },
    {
        "title": "Na estrutura básica de um pseudocódigo, qual etapa vem logo antes de \"mostrar resultado\"?",
        "options": [
            "processar dados",
            "declarar variáveis",
            "ler dados",
            "início",
        ],
        "correct": "processar dados",
        "points": 2,
        "when_wrong": "Os dados são processados antes de o resultado ser mostrado.",
    },
    {
        "title": "Qual palavra marca o final da estrutura básica de um pseudocódigo?",
        "options": ["fim", "início", "leia", "senao"],
        "correct": "fim",
        "points": 2,
        "when_wrong": "O pseudocódigo começa com início e termina com fim.",
    },
    {
        "title": "No exemplo da saudação, qual mensagem pede o nome da pessoa?",
        "options": [
            "Digite seu nome:",
            "Informe sua idade:",
            "Bom dia, aluno!",
            "Informe um número para ver sua tabuada:",
        ],
        "correct": "Digite seu nome:",
        "points": 2,
        "when_wrong": "O programa usa escreva(\"Digite seu nome: \") antes de ler o nome com leia.",
    },
    {
        "title": "Quantas vezes o laço para repete os cálculos no exemplo da tabuada?",
        "options": ["10 vezes", "5 vezes", "18 vezes", "1 vez"],
        "correct": "10 vezes",
        "points": 2,
        "when_wrong": "O contador vai de 1 até 10, então o laço repete os cálculos 10 vezes.",
    },
]


def main():
    print("Criando o formulário...")
    form_service, form = create_quiz_form(
        "Quiz: Lógica de Programação e Linguagens — Revisão Ampliada",
        "Quiz_Logica_Programacao_Linguagens_Revisao_Ampliada",
    )
    form_id = form["formId"]

    print(f"\nFormulário criado com sucesso!")
    print(f"Link para responder: {form['responderUri']}")
    print(f"Link para editar: https://docs.google.com/forms/d/{form_id}/edit")
    print(f'Formulário salvo na pasta "{DRIVE_FOLDER_NAME}".\n')

    requests = []
    for index, question in enumerate(QUIZ_QUESTIONS):
        requests.append(build_choice_question({**question, "index": index}))

    print("Adicionando perguntas...")
    form_service.forms().batchUpdate(formId=form_id, body={"requests": requests}).execute()
    print(f"Quiz criado com {len(QUIZ_QUESTIONS)} perguntas ({sum(question['points'] for question in QUIZ_QUESTIONS)} pontos no total).")


if __name__ == "__main__":
    main()
