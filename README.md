# Automação de cadastro em site

O arquivo "versao_1" deste projeto foi desenvolvida como parte de um curso, no qual o site de cadastro e o banco de dados utilizados foram previamente sugeridos pelo professor.
O objetivo inicial era praticar automação de tarefas repetitivas em um formulário web.

Durante o desenvolvimento, foram identificados alguns problemas:

1. Dependência de coordenadas de tela: mudanças de resolução, layout ou sistema operacional podem quebrar o funcionamento.

2. A automação dependia de foco da janela, impedindo o uso do computador durante a execução do script.

3. O arquivo CSV precisava estar previamente importado e disponível localmente.

A fim de trazer melhorias e solucionar os problemas (1) e (2), resolvi, de forma independente, criar o arquivo "versao_2" e usar os recursos da biblioteca **Selenium** para fazer a automação desses cadastos.

O próximo passo é trazer a solução para um caso onde o banco de dados não está disponível localmente. 

## Como rodar: 

``` 
python versao_1.py
```

O melhor arquivo para rodar é este:
``` 
python versao_2.py
```

Isso porque não depende de coordenadas.