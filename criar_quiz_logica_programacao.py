from forms_defaults import DRIVE_FOLDER_NAME, build_choice_question, create_quiz_form

QUIZ_QUESTIONS = [
    {
        "title": "Em termos simples, o que é lógica?",
        "options": [
            "A maneira como organizamos ideias para resolver um problema ou tomar uma decisão",
            "Um tipo de linguagem de programação",
            "Um programa que instala o computador",
            "Uma forma de desenhar sites",
        ],
        "correct": "A maneira como organizamos ideias para resolver um problema ou tomar uma decisão",
        "points": 3,
        "when_wrong": "Lógica é a maneira como organizamos ideias para resolver um problema ou tomar uma decisão.",
    },
    {
        "title": "No exemplo do guarda-chuva, o que é uma decisão lógica?",
        "options": [
            "Usar uma condição (está chovendo?) e tomar uma ação com base nela",
            "Levar o guarda-chuva todos os dias, chovendo ou não",
            "Pedir para o computador decidir sozinho",
            "Escrever um código em JavaScript",
        ],
        "correct": "Usar uma condição (está chovendo?) e tomar uma ação com base nela",
        "points": 3,
        "when_wrong": "Decisão lógica é usar uma condição e tomar uma ação com base nela, como levar o guarda-chuva se estiver chovendo.",
    },
    {
        "title": "O que é lógica de programação?",
        "options": [
            "O conjunto de regras e ideias usadas para criar instruções que o computador consiga entender",
            "Um aplicativo para celular",
            "O nome de uma linguagem de programação",
            "A parte visual de um site",
        ],
        "correct": "O conjunto de regras e ideias usadas para criar instruções que o computador consiga entender",
        "points": 3,
        "when_wrong": "Lógica de programação é o conjunto de regras e ideias para criar instruções que o computador entenda.",
    },
    {
        "title": "Por que precisamos aprender lógica antes de escrever código?",
        "options": [
            "Para organizar os passos da maneira certa e evitar erros",
            "Para instalar o JavaScript no computador",
            "Para criar imagens mais bonitas",
            "Para aprender inglês",
        ],
        "correct": "Para organizar os passos da maneira certa e evitar erros",
        "points": 3,
        "when_wrong": "A lógica ajuda a organizar os passos, planejar o código e evitar erros comuns.",
    },
    {
        "title": "No exemplo de preparar um lanche, o que acontece se os passos forem feitos fora de ordem?",
        "options": [
            "Pode dar errado, como acontece na programação",
            "O computador corrige sozinho",
            "Nada acontece",
            "O lanche fica pronto mais rápido",
        ],
        "correct": "Pode dar errado, como acontece na programação",
        "points": 3,
        "when_wrong": "Se os passos forem feitos fora de ordem, pode dar errado. O mesmo acontece na programação.",
    },
    {
        "title": "O que é pseudocódigo?",
        "options": [
            "Uma maneira de escrever os passos de um programa usando palavras comuns",
            "Uma linguagem usada só no Google",
            "Um tipo de erro no código",
            "Um aplicativo de celular",
        ],
        "correct": "Uma maneira de escrever os passos de um programa usando palavras comuns",
        "points": 3,
        "when_wrong": "Pseudocódigo é escrever os passos de um programa com palavras comuns, para planejar antes de codificar.",
    },
    {
        "title": "Qual é o pseudocódigo correto do exemplo da luz?",
        "options": [
            'Se a luz estiver acesa, mostrar "Luz acesa". Senão, mostrar "Luz apagada".',
            'Mostrar "Luz acesa" sempre',
            "Ligar a luz e depois desligar",
            "Escrever JavaScript para a lâmpada",
        ],
        "correct": 'Se a luz estiver acesa, mostrar "Luz acesa". Senão, mostrar "Luz apagada".',
        "points": 3,
        "when_wrong": 'O exemplo da apostila é: se a luz estiver acesa, mostrar "Luz acesa"; senão, mostrar "Luz apagada".',
    },
    {
        "title": "O que é uma linguagem de programação?",
        "options": [
            "Um conjunto de regras, símbolos e comandos que o computador consegue entender e executar",
            "Um idioma como português, inglês ou espanhol",
            "Um programa de desenho",
            "Um site da internet",
        ],
        "correct": "Um conjunto de regras, símbolos e comandos que o computador consegue entender e executar",
        "points": 3,
        "when_wrong": "Linguagem de programação é um conjunto de regras, símbolos e comandos que o computador entende e executa.",
    },
    {
        "title": "Quem criou o JavaScript e em que ano?",
        "options": [
            "Brendan Eich, em 1995, na empresa Netscape",
            "Bill Gates, em 1991, na Microsoft",
            "Steve Jobs, em 1972, na Apple",
            "Guido van Rossum, em 1991",
        ],
        "correct": "Brendan Eich, em 1995, na empresa Netscape",
        "points": 3,
        "when_wrong": "O JavaScript foi criado por Brendan Eich em 1995, enquanto trabalhava na Netscape.",
    },
    {
        "title": "Como eram as páginas da internet antes do JavaScript?",
        "options": [
            "Estáticas, com apenas texto e imagens",
            "Com jogos e animações",
            "Com menus interativos",
            "Com formulários que validavam sozinhos",
        ],
        "correct": "Estáticas, com apenas texto e imagens",
        "points": 3,
        "when_wrong": "Antes do JavaScript, as páginas eram estáticas, ou seja, apenas texto e imagens.",
    },
    {
        "title": "Com o JavaScript, o que passou a ser possível nas páginas da web?",
        "options": [
            "Exibir mensagens, criar menus, validar formulários e fazer animações",
            "Apenas escrever textos",
            "Apenas criar imagens",
            "Instalar o Windows",
        ],
        "correct": "Exibir mensagens, criar menus, validar formulários e fazer animações",
        "points": 3,
        "when_wrong": "Com o JavaScript ficou possível exibir mensagens, criar menus, validar formulários, animações e atualizar conteúdos.",
    },
    {
        "title": "Por que o JavaScript é importante, segundo a apostila?",
        "options": [
            "É universal, não precisa de instalação e é usado do início ao fim do site",
            "Só funciona no Google Chrome",
            "Precisa ser instalado no computador",
            "Serve apenas para jogos",
        ],
        "correct": "É universal, não precisa de instalação e é usado do início ao fim do site",
        "points": 3,
        "when_wrong": "O JavaScript funciona nos navegadores, não precisa de instalação e é usado do início ao fim do site.",
    },
    {
        "title": "Por que estamos aprendendo JavaScript nesta apostila?",
        "options": [
            "Porque é a linguagem da Web, fácil de começar e muito poderosa",
            "Porque é a única linguagem que existe",
            "Porque substitui o português",
            "Porque não precisa de lógica",
        ],
        "correct": "Porque é a linguagem da Web, fácil de começar e muito poderosa",
        "points": 3,
        "when_wrong": "Aprendemos JavaScript porque é a linguagem da Web, fácil de começar e muito poderosa.",
    },
    {
        "title": "Qual linguagem a apostila cita como simples e poderosa, criada em 1991?",
        "options": ["Python", "Java", "C", "SQL"],
        "correct": "Python",
        "points": 3,
        "when_wrong": "Python (1991) é conhecida por ser simples e poderosa.",
    },
    {
        "title": "Qual plataforma online a apostila indica para praticar pseudocódigo?",
        "options": [
            "Portugol Webstudio",
            "Google Chrome",
            "Microsoft Word",
            "Photoshop",
        ],
        "correct": "Portugol Webstudio",
        "points": 3,
        "when_wrong": "A apostila indica o Portugol Webstudio (https://portugol.dev/) para praticar algoritmos.",
    },
    {
        "title": "Qual é a estrutura básica de um pseudocódigo?",
        "options": [
            "início, declarar variáveis, ler dados, processar dados, mostrar resultado, fim",
            "HTML, CSS e JavaScript",
            "abrir, fechar e salvar",
            "título, parágrafo e imagem",
        ],
        "correct": "início, declarar variáveis, ler dados, processar dados, mostrar resultado, fim",
        "points": 3,
        "when_wrong": "Em geral o pseudocódigo começa em início, declara variáveis, lê e processa dados, mostra o resultado e termina em fim.",
    },
    {
        "title": "No Portugol, qual comando mostra uma mensagem na tela?",
        "options": ["escreva", "leia", "se", "para"],
        "correct": "escreva",
        "points": 3,
        "when_wrong": "O comando escreva mostra uma mensagem na tela, como em escreva(\"Bom dia, aluno!\").",
    },
    {
        "title": "No Portugol, qual comando lê um dado digitado pelo usuário?",
        "options": ["leia", "escreva", "senao", "limpa"],
        "correct": "leia",
        "points": 3,
        "when_wrong": "O comando leia recebe o que a pessoa digitou, como em leia(nome) ou leia(idade).",
    },
    {
        "title": "No exemplo da idade, o que o se / senao faz?",
        "options": [
            "Toma uma decisão: se a idade for menor que 18, mostra uma mensagem; senão, mostra outra",
            "Repete a tabuada várias vezes",
            "Lê o nome da pessoa",
            "Apaga a tela",
        ],
        "correct": "Toma uma decisão: se a idade for menor que 18, mostra uma mensagem; senão, mostra outra",
        "points": 3,
        "when_wrong": "se / senao é uma decisão: compara a idade e mostra a mensagem correspondente.",
    },
    {
        "title": "No exemplo da tabuada, qual estrutura é usada para repetir os cálculos?",
        "options": [
            "para (laço de repetição)",
            "se / senao",
            "escreva",
            "cadeia",
        ],
        "correct": "para (laço de repetição)",
        "points": 3,
        "when_wrong": "O comando para é um laço de repetição, usado para repetir os cálculos da tabuada.",
    },
    {
        "title": "No exemplo do guarda-chuva, qual é a condição que define a decisão?",
        "options": [
            "Está chovendo?",
            "Qual é a cor do guarda-chuva?",
            "A escola está aberta?",
            "O guarda-chuva está molhado?",
        ],
        "correct": "Está chovendo?",
        "points": 2,
        "when_wrong": "A condição do exemplo é \"está chovendo?\": se sim, leva o guarda-chuva; se não, não leva.",
    },
    {
        "title": "Qual é a lógica para mostrar \"Bom dia!\" quando o usuário acessar a página?",
        "options": [
            "1. Abrir a página. 2. Mostrar a mensagem \"Bom dia!\" na tela.",
            "1. Mostrar a mensagem \"Bom dia!\". 2. Fechar a página.",
            "1. Apagar a página. 2. Abrir a mensagem.",
            "1. Escrever em Python. 2. Instalar a página.",
        ],
        "correct": "1. Abrir a página. 2. Mostrar a mensagem \"Bom dia!\" na tela.",
        "points": 2,
        "when_wrong": "A lógica é: abrir a página e, depois, mostrar a mensagem \"Bom dia!\" na tela.",
    },
    {
        "title": "Com o que a apostila compara aprender lógica de programação?",
        "options": [
            "Montar um quebra-cabeça",
            "Tocar violão",
            "Cozinhar um bolo",
            "Jogar futebol",
        ],
        "correct": "Montar um quebra-cabeça",
        "points": 2,
        "when_wrong": "Aprender lógica é como montar um quebra-cabeça: você observa as peças, organiza com paciência e monta uma imagem coerente.",
    },
    {
        "title": "No exemplo de preparar um lanche, qual é o primeiro passo?",
        "options": [
            "Abrir o armário",
            "Pegar o pão",
            "Comer o pão",
            "Colocar o pão no prato",
        ],
        "correct": "Abrir o armário",
        "points": 2,
        "when_wrong": "O primeiro passo do lanche é abrir o armário; só depois se pega o pão.",
    },
    {
        "title": "No exemplo do lanche, qual passo vem logo depois de pegar a manteiga?",
        "options": [
            "Passar a manteiga no pão",
            "Comer o pão",
            "Abrir o armário",
            "Pegar o pão",
        ],
        "correct": "Passar a manteiga no pão",
        "points": 2,
        "when_wrong": "Depois de pegar a manteiga, o passo seguinte é passar a manteiga no pão.",
    },
    {
        "title": "Qual linguagem de 1972 é citada como base para muitas linguagens modernas?",
        "options": ["C", "Python", "Java", "Cobol"],
        "correct": "C",
        "points": 2,
        "when_wrong": "A linguagem C (1972) é a base para muitas linguagens modernas.",
    },
    {
        "title": "Qual linguagem de 1995 é usada em grandes sistemas e aplicativos Android?",
        "options": ["Java", "Python", "C", "Fortran"],
        "correct": "Java",
        "points": 2,
        "when_wrong": "Java (1995) é usada em grandes sistemas e aplicativos Android.",
    },
    {
        "title": "Para que foram criadas as primeiras linguagens, como Fortran (1957) e Cobol (1959)?",
        "options": [
            "Para resolver problemas matemáticos e comerciais",
            "Para criar jogos de celular",
            "Para deixar as páginas da web interativas",
            "Para editar imagens",
        ],
        "correct": "Para resolver problemas matemáticos e comerciais",
        "points": 2,
        "when_wrong": "Fortran e Cobol surgiram no século XX para resolver problemas matemáticos e comerciais.",
    },
    {
        "title": "Em quais áreas o Python é aplicado, segundo a apostila?",
        "options": [
            "Ciência de dados, inteligência artificial e automação de tarefas",
            "Apenas criação de páginas web interativas",
            "Apenas sistemas operacionais",
            "Apenas bancos de dados",
        ],
        "correct": "Ciência de dados, inteligência artificial e automação de tarefas",
        "points": 2,
        "when_wrong": "O Python é aplicado em ciência de dados, inteligência artificial e automação de tarefas.",
    },
    {
        "title": "Para que a linguagem C# (C Sharp) é utilizada?",
        "options": [
            "Aplicativos Windows e jogos feitos com o motor gráfico Unity",
            "Gerenciar bancos de dados",
            "Sites com WordPress",
            "Deixar o JavaScript mais seguro",
        ],
        "correct": "Aplicativos Windows e jogos feitos com o motor gráfico Unity",
        "points": 2,
        "when_wrong": "O C# é usado para criar aplicativos Windows e jogos desenvolvidos com a Unity.",
    },
    {
        "title": "Em quais plataformas o PHP é amplamente usado?",
        "options": [
            "Sites e servidores web, como o WordPress",
            "Jogos com Unity",
            "Aplicativos Android",
            "Sistemas operacionais",
        ],
        "correct": "Sites e servidores web, como o WordPress",
        "points": 2,
        "when_wrong": "O PHP é muito usado em sites e servidores web, especialmente em plataformas como o WordPress.",
    },
    {
        "title": "Para que serve o SQL?",
        "options": [
            "Gerenciar bancos de dados em sistemas e aplicativos",
            "Criar jogos com Unity",
            "Estilizar páginas web",
            "Criar animações no navegador",
        ],
        "correct": "Gerenciar bancos de dados em sistemas e aplicativos",
        "points": 2,
        "when_wrong": "O SQL é essencial para o gerenciamento de bancos de dados em sistemas e aplicativos.",
    },
    {
        "title": "O que é o TypeScript?",
        "options": [
            "Uma versão mais robusta e segura do JavaScript",
            "Uma linguagem para bancos de dados",
            "Uma linguagem criada para jogos com Unity",
            "Um editor de imagens",
        ],
        "correct": "Uma versão mais robusta e segura do JavaScript",
        "points": 2,
        "when_wrong": "O TypeScript é uma versão mais robusta e segura do JavaScript, ideal para grandes sistemas.",
    },
    {
        "title": "Quais são as duas habilidades básicas a desenvolver antes de escrever código em JavaScript?",
        "options": [
            "Pensar como programador e saber onde escrever e testar os códigos",
            "Desenhar bem e digitar rápido",
            "Falar inglês e instalar programas",
            "Decorar comandos e copiar códigos prontos",
        ],
        "correct": "Pensar como programador e saber onde escrever e testar os códigos",
        "points": 2,
        "when_wrong": "As duas habilidades são pensar como programador (lógica) e saber onde escrever e testar os códigos.",
    },
    {
        "title": "No pseudocódigo da tarefa simples (copo de água), qual passo vem depois de \"encher com água\"?",
        "options": [
            "beber a água",
            "pegar o copo",
            "fim",
            "início",
        ],
        "correct": "beber a água",
        "points": 2,
        "when_wrong": "A ordem é: pegar o copo, encher com água e beber a água.",
    },
    {
        "title": "No pseudocódigo com decisão, o que é mostrado se a idade for maior ou igual a 18?",
        "options": [
            "Você é maior de idade",
            "Você é menor de idade",
            "Nada é mostrado",
            "Bom dia, aluno!",
        ],
        "correct": "Você é maior de idade",
        "points": 2,
        "when_wrong": "Se a idade for maior ou igual a 18, mostra \"Você é maior de idade\"; senão, mostra \"Você é menor de idade\".",
    },
    {
        "title": "Qual é uma vantagem de usar pseudocódigo?",
        "options": [
            "Reduz erros, pois o raciocínio já está organizado",
            "Faz o programa rodar mais rápido",
            "Dispensa o uso de lógica",
            "Substitui o computador",
        ],
        "correct": "Reduz erros, pois o raciocínio já está organizado",
        "points": 2,
        "when_wrong": "O pseudocódigo ajuda a planejar, reduz erros, facilita a explicação e desenvolve o pensamento lógico.",
    },
    {
        "title": "No exemplo da saudação em Portugol, qual palavra declara a variável nome como texto?",
        "options": ["cadeia", "inteiro", "leia", "escreva"],
        "correct": "cadeia",
        "points": 2,
        "when_wrong": "Em Portugol, cadeia declara uma variável de texto, como em cadeia nome.",
    },
    {
        "title": "No exemplo da tabuada, qual comando limpa a tela antes de mostrar os resultados?",
        "options": ["limpa()", "leia()", "escreva()", "para()"],
        "correct": "limpa()",
        "points": 2,
        "when_wrong": "O comando limpa() apaga a tela antes de mostrar a tabuada.",
    },
    {
        "title": "No exemplo da tabuada, até qual valor o contador chega no laço para?",
        "options": [
            "Até 10 (contador <= 10)",
            "Até 5",
            "Até 18",
            "Até 100",
        ],
        "correct": "Até 10 (contador <= 10)",
        "points": 2,
        "when_wrong": "O laço para vai de 1 até 10 (contador <= 10), mostrando a tabuada de 1 a 10.",
    },
]


def main():
    print("Criando o formulário...")
    form_service, form = create_quiz_form(
        "Quiz: Lógica de Programação e Linguagens — Completo",
        "Quiz_Logica_Programacao_Linguagens_Completo",
    )
    form_id = form["formId"]

    print(f"\nFormulário criado com sucesso!")
    print(f"Link para responder: {form['responderUri']}")
    print(f"Link para editar: https://docs.google.com/forms/d/{form_id}/edit")
    print(f'Formulário salvo na pasta "{DRIVE_FOLDER_NAME}".\n')

    requests = []
    for index, question in enumerate(QUIZ_QUESTIONS):
        question_with_index = {**question, "index": index}
        requests.append(build_choice_question(question_with_index))

    print("Adicionando perguntas...")
    form_service.forms().batchUpdate(formId=form_id, body={"requests": requests}).execute()
    print(f"Quiz criado com {len(QUIZ_QUESTIONS)} perguntas ({sum(question['points'] for question in QUIZ_QUESTIONS)} pontos no total).")


if __name__ == '__main__':
    main()
