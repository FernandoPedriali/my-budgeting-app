## 🎯 **Objetivo**:
Criar a base do projeto e funcionalidades essenciais (Categorias, Contas, Transações Simples) **Duração estimada**: 2-3 semanas
### Fase A: Setup e Estrutura Base
(Início obrigatório)

1. [x] Definir nome do projeto
       my-budgeting-app
2. [x] Definir estrutura de pastas do projeto
3. [x] Criar repositório Git
       https://github.com/FernandoPedriali/my-budgeting-app
4. [x] Definir convenções de código (PEP 8, nomenclaturas)
5. [x] Criar arquivo README.md com instruções de setup
6. [x] Configurar ambiente virtual Python (.venv e .vscode)
7. [x] Criar pyproject.toml com dependências iniciais
8. [x] Configurar Docker para desenvolvimento local
9. [x] Configurar docker-compose.yml (app + PostgreSQL)
10. [x] Criar .env.example com variáveis de ambiente
11. [x] Configurar .gitignore

### Fase B: Design System
(Pode iniciar em paralelo com Fase C)

12. [ ] Definir paleta de cores (light/dark mode)
13. [ ] Definir tipografia padrão
14. [ ] Definir espaçamentos e tamanhos (grid system)
15. [ ] Definir componentes de UI reutilizáveis
16. [ ] Criar guia de estilos básico

### Fase C: Backend - Database e Models Base
(Depende da Fase A)

17. [x] Configurar conexão SQLAlchemy com PostgreSQL
18. [x] Criar engine e session do SQLAlchemy
19. [x] Configurar Alembic para migrations
20. [x] Criar model base (Base, timestamps, soft delete)
21. [x] Criar model `Category`
22. [x] Criar model `Account`
23. [x] Criar model `Transaction` (versão simples - sem recorrência/parcelas)
24. [x] Criar migration inicial (estrutura base)

### Fase D: Backend - Schemas
(Depende da Fase C)

25. [x] Criar schemas base (ResponseBase, PaginationParams)
26. [x] Criar schemas para Category (Create, Update, Response, List)
27. [x] Criar schemas para Account (Create, Update, Response, List)
28. [x] Criar schemas para Transaction simples (Create, Update, Response, List)

### Fase E: Backend - Repositories
(Depende da Fase D)

29. [x] Criar repository base com operações CRUD genéricas
30. [x] Criar CategoryRepository (list, get_by_id, create, update, delete, get_by_type)
31. [x] Criar AccountRepository (list, get_by_id, create, update, delete, update_balance, get_active)
32. [x] Criar TransactionRepository (list, get_by_id, create, update, delete, get_by_account, get_by_category, get_by_period, get_by_status)

### Fase F: Backend - Services
(Depende da Fase E)

33. [x] Criar CategoryService (validate_category_type, check_category_in_use)
34. [x] Criar AccountService (calculate_balance, validate_account_type, check_account_deletable)
35. [x] Criar TransactionService básico:
    - create_transaction (com atualização de saldo)
    - update_transaction (com recalculo de saldo)
    - delete_transaction (com recalculo de saldo)
    - change_transaction_status (pendente <-> efetivada)
    - validate_transaction_amount
    - handle_negative_transactions (estornos)

### Fase G: Backend - API REST
(Depende da Fase F)

36. [x] Criar aplicação FastAPI principal
37. [x] Configurar CORS
38. [x] Configurar middleware de erros
39. [x] Criar estrutura de routers
40. [x] Configurar logging
41. [x] Implementar exception handlers personalizados
42. [x] Implementar mensagens de erro padronizadas
	 - [x] **Endpoints - Categories:** 
		- [x] GET /api/categories (listar todas) 
		- [x] GET /api/categories/{id} (buscar por ID)
		- [x] POST /api/categories (criar)
		- [x] PUT /api/categories/{id} (atualizar)
		- [x] DELETE /api/categories/{id} (deletar)
		- [x] GET /api/categories/by-type/{type} (filtrar por tipo)
	- [x] **Endpoints - Accounts:**
		- [x] GET /api/accounts (listar todas)
		- [x] GET /api/accounts/{id} (buscar por ID)
		- [x] POST /api/accounts (criar)
		- [x] PUT /api/accounts/{id} (atualizar)
		- [x] DELETE /api/accounts/{id} (deletar)
		- [x] GET /api/accounts/{id}/balance (obter saldo atual)
		- [x] GET /api/accounts/active (listar apenas ativas)
	- [x] **Endpoints - Transactions (básico):** 
		- [x] GET /api/transactions (listar com filtros básicos)
		- [x] GET /api/transactions/{id} (buscar por ID)
		- [x] POST /api/transactions (criar simples)
		- [x] PUT /api/transactions/{id} (atualizar)
		- [x] DELETE /api/transactions/{id} (deletar)
		- [x] PATCH /api/transactions/{id}/status (mudar status)

### Fase H: Frontend - Componentes Base 
(Depende da Fase B, pode iniciar em paralelo com Fase G)

62. [ ] Configurar NiceGUI
63. [ ] Configurar tema light/dark mode
64. [ ] Configurar cores do tema (Quasar)
65. [ ] Criar helper de formatação de moeda (BRL)
66. [ ] Criar helper de formatação de data
67. [ ] Criar helper de validação de formulários
68. [ ] Criar helper de requisições HTTP (wrapper)
69. [ ] Criar helper de notificações (toast)
70. [ ] Criar componente `Card` customizado
71. [ ] Criar componente `Button` (primary, secondary, danger)
72. [ ] Criar componente `Input` (text, number, date, select)
73. [ ] Criar componente `Modal` (confirm, form, info)
74. [ ] Criar componente `DataTable` (com paginação, filtros)
75. [ ] Criar componente `Loader` (spinner)
76. [ ] Criar componente `Alert` (success, error, warning, info)
77. [ ] Criar componente `Badge` (status, tags)
78. [ ] Criar componente `EmptyState` (sem dados)
79. [ ] Criar componente `CurrencyInput` (formatado BRL)
80. [ ] Criar componente `ColorPicker`
81. [ ] Criar componente `IconPicker`
82. [ ] Criar componente `ConfirmDialog`

### Fase I: Frontend - Layout e Navegação
(Depende da Fase H)

83. [ ] Criar layout base (sidebar + content)
84. [ ] Criar sidebar com menu (Dashboard, Transações, Contas, Categorias)
85. [ ] Implementar navegação entre páginas
86. [ ] Criar header com título e toggle dark/light mode
87. [ ] Implementar breadcrumb
88. [ ] Criar página 404

### Fase J: Frontend - Página de Categorias
(Depende da Fase I e Fase G completa)

89. [ ] Criar layout da página
90. [ ] Implementar listagem de categorias (grid/lista)
91. [ ] Implementar filtro por tipo (receita/despesa)
92. [ ] Implementar busca por nome
93. [ ] Criar modal de criação de categoria
94. [ ] Criar modal de edição de categoria
95. [ ] Implementar exclusão de categoria (com confirmação)
96. [ ] Implementar validação: não permitir excluir categoria em uso
97. [ ] Implementar feedback visual (loading, erros, sucesso)
98. [ ] Implementar empty state

### Fase K: Frontend - Página de Contas
(Depende da Fase I e Fase G completa)

99. [ ] Criar layout da página
100. [ ] Implementar listagem de contas (cards)
101. [ ] Exibir saldo atual de cada conta
102. [ ] Implementar filtro por tipo de conta
103. [ ] Implementar busca por nome
104. [ ] Criar modal de criação de conta
105. [ ] Criar modal de edição de conta
106. [ ] Implementar ativação/desativação de conta
107. [ ] Implementar exclusão de conta (com confirmação)
108. [ ] Implementar validação: não permitir excluir conta com transações
109. [ ] Exibir resumo total (saldo geral)
110. [ ] Implementar feedback visual

### Fase L: Frontend - Página de Transações Simples
(Depende da Fase I e Fase G completa)

111. [ ] Criar layout da página
112. [ ] Implementar listagem de transações (tabela)
113. [ ] Implementar filtros básicos: - Por período (data inicial e final) - Por conta - Por categoria - Por tipo (receita/despesa) - Por status (pendente/efetivada)
114. [ ] Implementar busca por descrição
115. [ ] Implementar ordenação (data, valor, categoria)
116. [ ] Criar modal de criação de transação simples
117. [ ] Criar modal de edição de transação
118. [ ] Implementar exclusão de transação (com confirmação)
119. [ ] Implementar mudança de status (pendente <-> efetivada)
120. [ ] Implementar badge visual para estornos (valores negativos)
121. [ ] Exibir resumo do período (total receitas, despesas, saldo)
122. [ ] Implementar paginação
123. [ ] Implementar feedback visual

### Fase M: Testes Básicos Sprint 1
(Depende de todas as fases anteriores)

124. [ ] Configurar pytest
125. [ ] Criar fixtures (database, client, test data)
126. [ ] Testes unitários: Models básicos
127. [ ] Testes de integração: Endpoints Categories
128. [ ] Testes de integração: Endpoints Accounts
129. [ ] Testes de integração: Endpoints Transactions básicos
130. [ ] Testes de regras: Atualização de saldo ao criar/editar/deletar transação
131. [ ] Testes de regras: Validação de valores negativos (estornos)

### **ENTREGA SPRINT 1**:
Sistema funcional com CRUD completo de Categorias, Contas e Transações simples, com controle de saldo.

---
