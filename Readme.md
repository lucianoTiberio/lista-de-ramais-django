#  Lista de Ramais

Sistema web desenvolvido em Django para cadastro, consulta e gestão de ramais telefônicos de colaboradores de uma empresa.

---

##  O Problema (A Dor)

Em empresas com várias filiais, setores e colaboradores, é comum que a lista de ramais telefônicos fique espalhada em planilhas desatualizadas, murais impressos ou grupos de mensagens — dificultando encontrar rapidamente o contato certo. Isso gera:

- Perda de tempo procurando o ramal de um colaborador ou setor específico;
- Informações desatualizadas (colaboradores que mudaram de setor, filial ou saíram da empresa);
- Falta de controle sobre quem cadastra, edita ou remove essas informações;
- Ausência de um histórico/log de alterações para auditoria.

##  A Solução

O **Lista de Ramais** centraliza todos os contatos internos (nome, e-mail, ramal, setor e filial) em um único sistema web, acessível por qualquer colaborador para consulta, e com uma área administrativa protegida por login para cadastro, edição e exclusão dos registros — mantendo tudo sempre atualizado e com rastreabilidade das alterações.

##  Principais Funcionalidades

- **Consulta pública**: qualquer pessoa pode visualizar a lista de ramais, sem necessidade de login;
- **Busca/filtro dinâmico**: pesquisa por nome, e-mail, ramal, setor ou filial;
- **Paginação**: listagem organizada em páginas (25 registros por página);
- **Autenticação de administrador**: login/logout para liberar as ações de gestão;
- **Cadastro de colaboradores**: formulário validado (nome único, e-mail, ramal, setor e filial);
- **Edição de cadastros**: atualização dos dados de um colaborador já cadastrado;
- **Exclusão com confirmação**: tela de confirmação antes de remover um registro permanentemente;
- **Painel administrativo do Django**: gestão avançada dos registros via `/admin`;
- **Sistema de logs**: registro automático de quem criou, editou ou excluiu um cadastro, com rotação diária dos arquivos de log e limpeza automática de logs com mais de 30 dias.

##  Tecnologias Utilizadas

- **Python 3**
- **Django** (framework web)
- **SQLite** (banco de dados padrão de desenvolvimento)
- **python-dotenv** (gerenciamento de variáveis de ambiente)
- **Bootstrap 5** (estilização do front-end)
- **Django Templates** (renderização das páginas HTML)
- **Logging** nativo do Python/Django (com `TimedRotatingFileHandler`)

##  Como executar o projeto (Desenvolvimento)

### Pré-requisitos
- Python 3.10+ instalado
- Git instalado

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/lucianoTiberio/lista-de-ramais-django.git
cd lista-de-ramais

# 2. Crie e ative um ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 3. Instale as dependências
pip install django python-dotenv

# 4. Crie o arquivo .env na raiz do projeto com as variáveis:
# SECRET_KEY=sua-chave-secreta-aqui
# DEBUG=True

# 5. Rode as migrações do banco de dados
python manage.py makemigrations
python manage.py migrate

# 6. Crie um superusuário (para acessar login e área administrativa)
python manage.py createsuperuser

# 7. Inicie o servidor de desenvolvimento
python manage.py runserver
```

Acesse a aplicação em [http://127.0.0.1:8000/ramais/](http://127.0.0.1:8000/ramais/)

E o painel administrativo em [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

Desenvolvido por [Luciano Tiberio](https://www.linkedin.com/in/luciano-tiberio-532972a4/)