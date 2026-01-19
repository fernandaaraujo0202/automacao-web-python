A versão 1.0 deste projeto foi desenvolvida como parte de um curso, no qual o site de cadastro e o banco de dados utilizados foram previamente sugeridos pelo professor.
O objetivo inicial era praticar automação de tarefas repetitivas em um formulário web.

Durante o desenvolvimento, foram identificados alguns problemas:

1 - Dependência de coordenadas de tela: mudanças de resolução, layout ou sistema operacional podem quebrar o funcionamento.

2 - A automação dependia de foco da janela, impedindo o uso do computador durante a execução do script.

3 - O arquivo CSV precisava estar previamente importado e disponível localmente.

A versão 2.0 do projeto visa solucionar os problemas (1) e (2) trocando 'pyautogui' por 'Selenium' para automação web.