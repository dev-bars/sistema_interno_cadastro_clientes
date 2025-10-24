### Informações do projeto:
<p><b>No atual desafio que estou trabalhando, notei a necessidade de uma empresa parceira em relacionar uma base de dados 
  de seu cadastro de clientes e produtos adquiridos para futuramente efetuar ações de estratégias internas. </b>
  <br>  
 
<div style="display: inline_block">
<img alt="tailwind" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"> <br>
 Estou usando py para desenvolver o código protótipo desse sistema e log vou apresentar à gestora da empresa para validação e sequentemente interligar com demais necessidades de dados.

</div>
<br>
<ul>
<li><p>🧩 Fluxo lógico do cadastro de clientes/p></li>
1️⃣Quando o usuário escolhe “Cadastrar cliente”
O sistema fará:

Ler a lista de produtos existentes de produtos.txt.

Mostrar os produtos disponíveis (ex: 1 - Colchão, 2 - Travesseiro...).

Perguntar qual produto deseja associar ao cliente.

Se o produto existir, basta selecionar o número.

Se o produto não existir, oferecer a opção “Cadastrar novo produto”.

Caso o usuário escolha cadastrar novo produto:

Abrir a função cadastrar_produto() do módulo cadastro_produtos.py.

Após o cadastro, voltar para o cadastro do cliente e usar o novo produto selecionado.
<hr>
<li><p>⚙️ Estrutura modular do sistema</p></li>
Você terá dois arquivos principais:

🟢 cadastro_produtos.py

Responsável por:

Carregar e salvar produtos

Cadastrar novos produtos

Listar produtos


🟡 cadastro_clientes.py

Responsável por:

Carregar e salvar clientes

Cadastrar clientes (lendo os produtos existentes)

Alterar / excluir clientes (igual antes)

Usar funções de cadastro_produtos.py quando necessário
<hr>
<li><p>🔗 Comunicação entre os módulos</p></li>
O arquivo cadastro_clientes.py vai importar funções de cadastro_produtos.py, por exemplo:
from cadastro_produtos import carregar_produtos, listar_produtos, cadastrar_produto


Assim, quando o cliente for cadastrado, o código poderá:

Ver os produtos disponíveis.

Cadastrar um novo produto caso não exista.

Gravar o nome do produto escolhido no cadastro do cliente.
</ul>






### Meus contatos:
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/renanbars/) [![Whatsapp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://api.whatsapp.com/send/?phone=5519992817355&text&type=phone_number&app_absent=0)
<br><br>
