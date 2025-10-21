# 📱 PRD - Frontend MVP - My Budgeting App

**Versão**: 1.0  
**Data**: 13/10/2025  
**Autor**: Fernando Pedriali  
**Status**: Em Desenvolvimento

---

## 1. Visão Geral

### 1.1 Objetivo
Desenvolver interface web completa para o sistema de controle financeiro pessoal, permitindo gestão de categorias, contas e transações com atualização automática de saldos.

### 1.2 Escopo
MVP (Sprint 1) com funcionalidades essenciais de CRUD para os 3 módulos principais:
- Gestão de Categorias
- Gestão de Contas Financeiras
- Gestão de Transações

### 1.3 Fora do Escopo (Sprints Futuras)
- Dashboard com gráficos e analytics
- Transações recorrentes
- Transações parceladas
- Metas financeiras
- Relatórios avançados
- Importação de extratos
- Múltiplos usuários / Autenticação

---

## 2. Requisitos de Negócio

### 2.1 Problemas a Resolver
1. **Organização Financeira**: Usuário precisa categorizar receitas e despesas
2. **Controle de Saldos**: Usuário precisa saber quanto tem em cada conta
3. **Rastreamento**: Usuário precisa registrar e consultar todas as movimentações
4. **Integridade**: Sistema deve garantir saldos corretos automaticamente

### 2.2 Métricas de Sucesso
- Tempo para criar uma transação: < 30 segundos
- Tempo para visualizar saldo: < 3 segundos
- Taxa de erro em formulários: < 5%
- Satisfação do usuário: > 4/5

---

## 3. Requisitos Técnicos

### 3.1 Stack Tecnológica
- **Framework**: NiceGUI 1.4.0+
- **UI Library**: Quasar Framework (via NiceGUI)
- **HTTP Client**: httpx
- **API Base URL**: http://localhost:8000/api/v1
- **Navegação**: SPA (Single Page Application)

### 3.2 Design System
- **Paleta de Cores**: Já definida (Primary: #3B82F6, Success: #10B981, Error: #EF4444)
- **Componentes**: 20 componentes base já implementados
- **Responsividade**: Desktop-first (mobile em sprints futuras)
- **Tema**: Suporte a Light/Dark Mode

### 3.3 Componentes Disponíveis
- Card, Button, Input, Select, Modal
- Badge, Loader, Alert, Empty State
- DataTable, ConfirmDialog
- CurrencyInput, ColorPicker, IconPicker
- Formatters (moeda BRL, datas)
- Notification system (toasts)

---

## 4. Arquitetura Frontend

### 4.1 Estrutura de Páginas
```
Layout Base (Sidebar + Header + Content)
├── Dashboard (placeholder futuro)
├── Categorias
│   ├── Listagem
│   ├── Modal Criar
│   ├── Modal Editar
│   └── Dialog Deletar
├── Contas
│   ├── Listagem (Cards)
│   ├── Modal Criar
│   ├── Modal Editar
│   └── Dialog Deletar
├── Transações
│   ├── Listagem (Tabela)
│   ├── Modal Criar
│   ├── Modal Editar
│   ├── Dialog Deletar
│   └── Dialog Mudar Status
└── 404 (Página não encontrada)
```

### 4.2 Camada de Serviços (API Client)
- `CategoryService` - Comunicação com /api/v1/categories
- `AccountService` - Comunicação com /api/v1/accounts
- `TransactionService` - Comunicação com /api/v1/transactions

### 4.3 Gerenciamento de Estado
- Estado local via variáveis Python (sem localStorage)
- Reload de dados após operações CRUD
- Sincronização automática de saldos

---

## 5. Especificação de Funcionalidades

## 5.1 Layout Base

### 5.1.1 Sidebar (Menu Lateral)
**Requisitos:**
- Largura: 256px (expansível) / 64px (colapsada)
- Posição: Fixa à esquerda
- Itens do Menu:
  - 🏠 Dashboard (desabilitado no MVP)
  - 📊 Transações
  - 💳 Contas
  - 🏷️ Categorias
  - ⚙️ Configurações (desabilitado no MVP)
- Item ativo: Destacado com cor primary
- Logo/Nome do app no topo
- Botão toggle para colapsar

**Comportamento:**
- Clicar em item navega para página
- Hover mostra tooltip (quando colapsado)
- Persiste estado (expandido/colapsado) na sessão

### 5.1.2 Header (Cabeçalho)
**Requisitos:**
- Altura: 64px
- Elementos:
  - Breadcrumb (Home > Página Atual)
  - Título da página
  - Toggle Dark/Light Mode
- Background: bg-primary
- Border bottom: 1px solid border-color

### 5.1.3 Content Area (Área de Conteúdo)
**Requisitos:**
- Padding: 32px
- Max-width: 100% (container-2xl em telas grandes)
- Background: bg-secondary
- Min-height: calc(100vh - 64px)

---

## 5.2 Página de Categorias

### 5.2.1 Visão Geral
Permite gerenciar categorias de receitas e despesas.

### 5.2.2 Layout da Página
**Componentes:**
- Header com título "Categorias" + botão "Nova Categoria"
- Filtros: 
  - Select de tipo (Todas / Receitas / Despesas)
  - Input de busca por nome
  - Toggle "Apenas Ativas"
- Grid de Cards (3-4 colunas)
- Empty State (se não houver categorias)

### 5.2.3 Card de Categoria
**Exibição:**
- Ícone (grande, colorido)
- Nome da categoria
- Tipo (Badge: verde para receita, vermelho para despesa)
- Descrição (truncada, 2 linhas max)
- Status (Badge: ativo/inativo)
- Ações (hover):
  - ✏️ Editar
  - 🗑️ Deletar

**Comportamento:**
- Hover: Elevação sutil (shadow)
- Cor de fundo do card baseada na cor da categoria (opacity 10%)

### 5.2.4 Modal Criar/Editar Categoria
**Campos:**
1. **Nome** (obrigatório, max 100 chars)
   - Input text
   - Validação: único, não vazio
   
2. **Tipo** (obrigatório)
   - Select: ["Receita", "Despesa"]
   
3. **Descrição** (opcional, max 500 chars)
   - Textarea
   
4. **Cor** (obrigatório, default: #6B7280)
   - ColorPicker com presets
   
5. **Ícone** (obrigatório, default: "tag")
   - IconPicker organizado

**Botões:**
- Cancelar (secondary)
- Salvar (primary)

**Validações Client-Side:**
- Nome: trim(), min 1 char
- Tipo: obrigatório
- Cor: formato hex (#RRGGBB)

**Integração API:**
- POST /api/v1/categories (criar)
- PUT /api/v1/categories/{id} (editar)

**Feedback:**
- Loading: Mostrar spinner no botão
- Sucesso: Toast verde + fechar modal + reload lista
- Erro: Toast vermelho com mensagem da API

### 5.2.5 Dialog Deletar Categoria
**Tipo:** Confirm Dialog (error variant)

**Título:** "Deletar Categoria"

**Mensagem:** 
```
Tem certeza que deseja deletar a categoria "{nome}"?

⚠️ Esta categoria não poderá ser deletada se houver transações associadas.
```

**Botões:**
- Cancelar
- Deletar (variant: error)

**Integração API:**
- DELETE /api/v1/categories/{id}?permanent=false (soft delete)

**Tratamento de Erros:**
- Se categoria tiver transações: Mostrar erro específico
  - "Não é possível deletar categoria com transações associadas. Delete as transações primeiro."

### 5.2.6 Filtros e Busca
**Funcionalidades:**
- **Filtro por Tipo**: 
  - Opções: Todas / Receitas / Despesas
  - Aplicar em tempo real
  
- **Busca por Nome**:
  - Debounce: 500ms
  - Case-insensitive
  - Busca também em descrição
  
- **Toggle Apenas Ativas**:
  - Default: ON
  - Filtra is_active=true

**Contador:**
- Mostrar "X categorias encontradas"

---

## 5.3 Página de Contas

### 5.3.1 Visão Geral
Permite gerenciar contas financeiras e visualizar saldos.

### 5.3.2 Layout da Página
**Componentes:**
- Header com título "Contas" + botão "Nova Conta"
- Card de Resumo (destaque):
  - Saldo Total Geral
  - Número de contas ativas
- Filtros:
  - Select de tipo
  - Input de busca
  - Toggle "Apenas Ativas"
- Grid de Cards de Contas (2-3 colunas)
- Empty State

### 5.3.3 Card de Resumo Geral
**Exibição:**
- Ícone: 💰
- Label: "Saldo Total"
- Valor: R$ X.XXX,XX (formatado, cor: primary)
- Sublabel: "X contas ativas"

**Atualização:**
- Recalcular sempre que lista de contas mudar
- Somar apenas contas ativas

### 5.3.4 Card de Conta
**Exibição:**
- Ícone (colorido, grande)
- Nome da conta
- Tipo (Badge)
- Saldo Atual (destaque, grande)
- Saldo Inicial (pequeno, cinza)
- Status (Badge: ativo/inativo)
- Ações (hover):
  - 👁️ Ver Detalhes (futura)
  - ✏️ Editar
  - 🗑️ Deletar

**Comportamento:**
- Cor de fundo baseada na cor da conta (opacity 10%)
- Saldo positivo: cor success
- Saldo negativo: cor error
- Hover: Elevação

### 5.3.5 Modal Criar/Editar Conta
**Campos:**
1. **Nome** (obrigatório, max 100 chars)
   - Input text
   - Validação: único, não vazio
   
2. **Tipo** (obrigatório)
   - Select: 
     - Conta Corrente
     - Poupança
     - Investimento
     - Cartão de Crédito
     - Dinheiro
     - Outro
   
3. **Saldo Inicial** (obrigatório no criar, readonly no editar)
   - CurrencyInput
   - Default: R$ 0,00
   - Permitir negativos
   
4. **Descrição** (opcional)
   - Textarea
   
5. **Cor** (obrigatório)
   - ColorPicker
   - Default: #3B82F6
   
6. **Ícone** (obrigatório)
   - IconPicker
   - Default: "wallet"

**Observações:**
- No modo EDITAR: Não permitir alterar saldo_inicial
- Mostrar aviso: "O saldo é atualizado automaticamente pelas transações"
- Saldo Atual: readonly, calculado pelo sistema

**Integração API:**
- POST /api/v1/accounts
- PUT /api/v1/accounts/{id}

### 5.3.6 Dialog Deletar Conta
**Tipo:** Confirm Dialog (error)

**Título:** "Deletar Conta"

**Mensagem:**
```
Tem certeza que deseja deletar a conta "{nome}"?
Saldo atual: R$ X.XXX,XX

⚠️ Esta conta não poderá ser deletada se houver transações associadas.
```

**Integração API:**
- DELETE /api/v1/accounts/{id}?permanent=false

**Tratamento de Erros:**
- Se conta tiver transações: Mostrar erro específico

---

## 5.4 Página de Transações

### 5.4.1 Visão Geral
Permite gerenciar transações financeiras e visualizar movimentações.

### 5.4.2 Layout da Página
**Componentes:**
- Header com título "Transações" + botão "Nova Transação"
- Card de Resumo do Período:
  - Total Receitas (verde)
  - Total Despesas (vermelho)
  - Saldo (azul se positivo, vermelho se negativo)
- Filtros Avançados (expansível):
  - Período (data início e fim)
  - Conta
  - Categoria
  - Tipo
  - Status
  - Busca por descrição
- DataTable com paginação
- Empty State

### 5.4.3 Card de Resumo do Período
**Exibição:**
```
┌─────────────────────────────────────────────────────┐
│  📊 Resumo do Período                               │
│                                                     │
│  ↗️ Receitas          ↘️ Despesas       💰 Saldo    │
│  R$ 5.000,00         R$ 3.250,00      R$ 1.750,00  │
│                                                     │
│  📅 Período: 01/10/2025 - 31/10/2025              │
│  📝 150 transações                                  │
└─────────────────────────────────────────────────────┘
```

**Atualização:**
- Recalcular quando filtros mudarem
- Recalcular após CRUD de transação

**Integração API:**
- GET /api/v1/transactions/summary

### 5.4.4 Filtros Avançados
**Campos:**
1. **Período**
   - Data Início (date input)
   - Data Fim (date input)
   - Presets: Hoje / Esta Semana / Este Mês / Últimos 30 dias
   
2. **Conta** (select)
   - Opções: Todas + lista de contas ativas
   
3. **Categoria** (select)
   - Opções: Todas + lista de categorias ativas
   
4. **Tipo** (select)
   - Todas / Receitas / Despesas
   
5. **Status** (select)
   - Todos / Pendente / Efetivada
   
6. **Busca** (input)
   - Placeholder: "Buscar por descrição..."
   - Debounce: 500ms

**Comportamento:**
- Botão "Filtrar" aplica filtros
- Botão "Limpar" reseta todos os filtros
- Fechar/Expandir painel de filtros

### 5.4.5 DataTable de Transações
**Colunas:**
1. **Data** (sortable)
   - Formato: DD/MM/YYYY
   - Width: 110px
   
2. **Descrição** (sortable)
   - Truncar em 40 chars
   - Tooltip com texto completo
   - Width: flex
   
3. **Categoria**
   - Badge com cor da categoria
   - Mostrar ícone + nome
   - Width: 150px
   
4. **Conta**
   - Badge com cor da conta
   - Mostrar ícone + nome
   - Width: 150px
   
5. **Valor** (sortable)
   - Formatado: R$ X.XXX,XX
   - Cor: verde (receita) / vermelho (despesa)
   - Prefixo: + ou -
   - Width: 130px
   - Align: right
   
6. **Status** (sortable)
   - Badge: "Pendente" (warning) / "Efetivada" (success)
   - Width: 110px
   
7. **Ações**
   - ✏️ Editar
   - 🔄 Mudar Status
   - 🗑️ Deletar
   - Width: 120px

**Comportamento:**
- Paginação: 50 itens por página
- Ordenação: Clicar no header da coluna
- Default: Ordenado por data DESC (mais recentes primeiro)
- Hover: Highlight da linha
- Clicar na linha: Expande detalhes (opcional MVP)

**Destaque Especial:**
- Transações com valor negativo (estornos): Badge "ESTORNO" em vermelho

### 5.4.6 Modal Criar/Editar Transação
**Campos:**
1. **Descrição** (obrigatório, max 200 chars)
   - Input text
   - Placeholder: "Ex: Supermercado, Salário, Aluguel"
   
2. **Valor** (obrigatório)
   - CurrencyInput
   - Permitir negativos (estornos)
   - Validação: não pode ser zero
   
3. **Tipo** (obrigatório)
   - Select: Receita / Despesa
   - Muda cor do preview
   
4. **Categoria** (obrigatório)
   - Select (filtrado por tipo)
   - Mostrar ícone + nome
   - Se tipo = Receita → mostrar apenas categorias de receita
   - Se tipo = Despesa → mostrar apenas categorias de despesa
   
5. **Conta** (obrigatório)
   - Select
   - Mostrar ícone + nome + saldo atual
   
6. **Data** (obrigatório)
   - Date input
   - Default: Hoje
   
7. **Status** (obrigatório)
   - Select: Pendente / Efetivada
   - Default: Pendente
   - Info icon com tooltip:
     "Transações efetivadas atualizam o saldo da conta imediatamente"
   
8. **Observações** (opcional, max 1000 chars)
   - Textarea

**Preview em Tempo Real:**
```
┌─────────────────────────────────┐
│  Preview da Transação          │
│                                │
│  💰 Supermercado               │
│  R$ 250,00                     │
│  13/10/2025                    │
│                                │
│  Nubank → Alimentação          │
│  Status: ⏳ Pendente           │
└─────────────────────────────────┘
```

**Validações:**
- Tipo da transação deve ser compatível com tipo da categoria
- Se incompatível: Erro "Categoria incompatível com o tipo de transação"

**Integração API:**
- POST /api/v1/transactions
- PUT /api/v1/transactions/{id}

**Feedback:**
- Ao criar/editar transação EFETIVADA:
  - Toast: "Transação salva! Saldo da conta atualizado."
- Ao criar/editar transação PENDENTE:
  - Toast: "Transação salva! O saldo será atualizado quando efetivada."

### 5.4.7 Dialog Mudar Status
**Tipo:** Confirm Dialog (warning)

**Título:** "Alterar Status da Transação"

**Mensagem (Pendente → Efetivada):**
```
Deseja efetivar esta transação?

{Descrição} - R$ {Valor}

✅ O saldo da conta será atualizado imediatamente.
```

**Mensagem (Efetivada → Pendente):**
```
Deseja marcar esta transação como pendente?

{Descrição} - R$ {Valor}

⚠️ O saldo da conta será ajustado (revertido).
```

**Botões:**
- Cancelar
- Confirmar (primary)

**Integração API:**
- PATCH /api/v1/transactions/{id}/status

**Feedback:**
- Toast: "Status alterado! Saldo atualizado."

### 5.4.8 Dialog Deletar Transação
**Tipo:** Confirm Dialog (error)

**Título:** "Deletar Transação"

**Mensagem:**
```
Tem certeza que deseja deletar esta transação?

{Descrição}
R$ {Valor} - {Data}

⚠️ Se a transação estava efetivada, o saldo da conta será ajustado.
```

**Integração API:**
- DELETE /api/v1/transactions/{id}

**Feedback:**
- Toast: "Transação deletada! Saldo ajustado."

---

## 6. Fluxos de Usuário

### 6.1 Fluxo: Criar Primeira Categoria
```
1. Usuário acessa página Categorias
2. Sistema mostra Empty State: "Nenhuma categoria encontrada"
3. Usuário clica em "Nova Categoria"
4. Sistema abre modal
5. Usuário preenche:
   - Nome: "Alimentação"
   - Tipo: "Despesa"
   - Cor: #EF4444 (vermelho)
   - Ícone: shopping-cart
6. Usuário clica "Salvar"
7. Sistema valida dados
8. Sistema envia POST /api/v1/categories
9. Sistema mostra loading no botão
10. API retorna sucesso (201)
11. Sistema mostra toast verde: "Categoria criada com sucesso!"
12. Sistema fecha modal
13. Sistema recarrega lista
14. Sistema mostra card da nova categoria
```

### 6.2 Fluxo: Criar Conta com Saldo Inicial
```
1. Usuário acessa página Contas
2. Usuário clica em "Nova Conta"
3. Sistema abre modal
4. Usuário preenche:
   - Nome: "Nubank"
   - Tipo: "Conta Corrente"
   - Saldo Inicial: R$ 5.000,00
   - Cor: #8B5CF6
   - Ícone: credit-card
5. Usuário clica "Salvar"
6. Sistema envia POST /api/v1/accounts
7. API cria conta com:
   - initial_balance = 5000.00
   - current_balance = 5000.00
8. Sistema mostra toast: "Conta criada com sucesso!"
9. Sistema mostra card da conta com saldo R$ 5.000,00
10. Sistema atualiza Card de Resumo Geral
```

### 6.3 Fluxo: Criar Transação Efetivada (Atualiza Saldo)
```
1. Usuário acessa página Transações
2. Usuário clica em "Nova Transação"
3. Sistema abre modal
4. Usuário preenche:
   - Descrição: "Supermercado"
   - Valor: R$ 250,00
   - Tipo: "Despesa"
   - Categoria: "Alimentação" (auto-filtrado por tipo)
   - Conta: "Nubank (R$ 5.000,00)"
   - Data: 13/10/2025
   - Status: "Efetivada"
5. Sistema mostra preview
6. Usuário clica "Salvar"
7. Sistema envia POST /api/v1/transactions
8. API processa:
   - Cria transação
   - Atualiza account.current_balance:
     5000.00 - 250.00 = 4750.00
9. API retorna sucesso (201)
10. Sistema mostra toast: "Transação salva! Saldo da conta atualizado."
11. Sistema fecha modal
12. Sistema recarrega:
    - Lista de transações
    - Resumo do período
13. Se usuário voltar para Contas:
    - Sistema mostra novo saldo: R$ 4.750,00
```

### 6.4 Fluxo: Mudar Status Pendente → Efetivada
```
1. Usuário visualiza transação pendente na tabela
2. Usuário clica em 🔄 "Mudar Status"
3. Sistema abre dialog de confirmação:
   "Deseja efetivar esta transação?"
   "✅ O saldo da conta será atualizado imediatamente."
4. Usuário clica "Confirmar"
5. Sistema envia PATCH /api/v1/transactions/{id}/status
   Body: {"status": "completed"}
6. API processa:
   - Atualiza transaction.status = "completed"
   - Atualiza account.current_balance
7. API retorna sucesso (200)
8. Sistema mostra toast: "Status alterado! Saldo atualizado."
9. Sistema recarrega dados
10. Tabela mostra badge "Efetivada"
11. Conta mostra novo saldo
```

### 6.5 Fluxo: Tentativa de Deletar Categoria com Transações
```
1. Usuário clica em 🗑️ Deletar categoria "Alimentação"
2. Sistema abre confirm dialog
3. Usuário clica "Deletar"
4. Sistema envia DELETE /api/v1/categories/{id}
5. API valida:
   - Categoria tem transações associadas
6. API retorna erro (400):
   {
     "success": false,
     "message": "Não é possível deletar categoria com transações associadas. Delete as transações primeiro."
   }
7. Sistema mostra toast vermelho com mensagem da API
8. Dialog permanece aberto ou fecha
9. Categoria não é deletada
```

---

## 7. Tratamento de Erros

### 7.1 Erros de Validação (422)
**Cenário:** Dados inválidos no formulário

**Resposta API:**
```json
{
  "success": false,
  "message": "Validation error",
  "errors": [
    {
      "field": "name",
      "message": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**Ação Frontend:**
- Mostrar erros abaixo dos campos correspondentes
- Highlight campos com erro (border vermelho)
- Toast geral: "Corrija os erros no formulário"

### 7.2 Erros de Negócio (400)
**Cenário:** Regra de negócio violada

**Resposta API:**
```json
{
  "success": false,
  "message": "Já existe uma categoria com o nome 'Alimentação'"
}
```

**Ação Frontend:**
- Toast vermelho com mensagem da API
- Manter modal aberto
- Focar campo problemático

### 7.3 Recurso Não Encontrado (404)
**Cenário:** Tentar editar/deletar algo que não existe

**Ação Frontend:**
- Toast: "Registro não encontrado. A página será recarregada."
- Fechar modal/dialog
- Recarregar lista

### 7.4 Erro de Servidor (500)
**Cenário:** Erro interno da API

**Ação Frontend:**
- Toast: "Erro no servidor. Tente novamente em instantes."
- Manter estado atual
- Log no console para debug

### 7.5 Erro de Conexão
**Cenário:** API não responde

**Ação Frontend:**
- Toast: "Erro de conexão. Verifique sua internet."
- Mostrar ícone de erro
- Botão "Tentar Novamente"

---

## 8. Requisitos Não-Funcionais

### 8.1 Performance
- Tempo de carregamento inicial: < 2s
- Tempo de resposta para ações: < 1s
- Tabela com 1000 transações: Carregar em < 3s
- Paginação: 50 itens por página (ajustável)

### 8.2 Usabilidade
- Formulários intuitivos com validação em tempo real
- Feedback visual para todas as ações
- Mensagens de erro claras e acionáveis
- Confirmação para ações destrutivas
- Loading states em todas as operações assíncronas

### 8.3 Acessibilidade
- Contraste de cores: WCAG AA
- Navegação por teclado funcional
- Tooltips informativos
- Labels descritivos em formulários

### 8.4 Responsividade
- MVP: Desktop-first (1024px+)
- Sprints Futuras: Tablets e Mobile

### 8.5 Compatibilidade
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

---

## 9. Dependências e Integrações

### 9.1 API Backend (Crítico)
- **Base URL**: http://localhost:8000/api/v1
- **Autenticação**: Nenhuma (MVP)
- **Headers**: Content-Type: application/json
- **Tratamento**: Todas as respostas devem ser tratadas (success/error)

### 9.2 Componentes Externos
- Todos os 20 componentes base já estão implementados
- Nenhuma dependência externa adicional necessária

---

## 10. Cronograma Estimado

### Fase I - Layout e Navegação (5 horas)
- Sidebar com menu
- Header com breadcrumb
- Sistema de rotas
- Página 404
- Dark mode toggle

### Fase J - Página de Categorias (8 horas)
- Layout e filtros
- Listagem
- Modais CRUD
- Integração API
- Testes manuais

### Fase K - Página de Contas (10 horas)
- Layout e filtros
- Cards de conta
- Resumo geral
- Modais CRUD
- Integração API
- Validações especiais (saldo)
- Testes manuais

### Fase L - Página de Transações (15 horas)
- Layout e filtros avançados
- DataTable complexa
- Resumo do período
- Modais CRUD
- Dialog mudar status
- Integração API (7 endpoints)
- Lógica de atualização de saldo
- Testes intensivos

### Fase M - Testes e Ajustes (6 horas)
- Testes de integração end-to-end
- Correção de bugs
- Ajustes de UX/UI
- Validação de regras de negócio
- Testes de performance
- Documentação de uso

**Total Estimado: 44 horas (5-6 dias úteis)**

---

## 11. Critérios de Aceitação

### 11.1 Categorias
- [ ] Usuário consegue criar categoria com todos os campos
- [ ] Usuário consegue editar categoria existente
- [ ] Usuário consegue deletar categoria (soft delete)
- [ ] Sistema impede deletar categoria com transações
- [ ] Filtros funcionam corretamente (tipo, busca, status)
- [ ] Empty state aparece quando não há categorias
- [ ] Cores e ícones aparecem corretamente nos cards
- [ ] Validações de formulário funcionam
- [ ] Toasts aparecem para todas as ações
- [ ] Lista recarrega automaticamente após CRUD

### 11.2 Contas
- [ ] Usuário consegue criar conta com saldo inicial
- [ ] Saldo inicial é readonly no modo edição
- [ ] Usuário consegue editar conta (exceto saldo)
- [ ] Usuário consegue deletar conta sem transações
- [ ] Sistema impede deletar conta com transações
- [ ] Card de resumo geral mostra saldo total correto
- [ ] Filtros funcionam corretamente
- [ ] Saldos aparecem formatados em BRL
- [ ] Cores indicam saldo positivo/negativo
- [ ] Toggle ativo/inativo funciona

### 11.3 Transações
- [ ] Usuário consegue criar transação simples
- [ ] Usuário consegue criar transação efetivada
- [ ] Saldo da conta é atualizado ao criar transação efetivada
- [ ] Categorias são filtradas por tipo da transação
- [ ] Usuário consegue editar transação
- [ ] Saldo é recalculado ao editar transação efetivada
- [ ] Usuário consegue deletar transação
- [ ] Saldo é ajustado ao deletar transação efetivada
- [ ] Usuário consegue mudar status pendente↔efetivada
- [ ] Saldo é atualizado ao mudar status
- [ ] Filtros avançados funcionam (data, conta, categoria, tipo, status)
- [ ] DataTable mostra dados paginados corretamente
- [ ] Ordenação por colunas funciona
- [ ] Resumo do período calcula valores corretos
- [ ] Badge de estorno aparece para valores negativos
- [ ] Preview da transação mostra dados em tempo real
- [ ] Validações impedem valor zero
- [ ] Validações impedem tipo incompatível com categoria

### 11.4 Layout e Navegação
- [ ] Sidebar navega corretamente entre páginas
- [ ] Item ativo destacado no menu
- [ ] Breadcrumb mostra caminho correto
- [ ] Dark mode toggle funciona
- [ ] Tema persiste na sessão
- [ ] Página 404 aparece para rotas inválidas
- [ ] Layout responsivo em desktop (1024px+)

### 11.5 Performance e UX
- [ ] Loading states aparecem durante operações
- [ ] Spinners aparecem em botões durante submit
- [ ] Toasts aparecem com mensagens corretas
- [ ] Confirmações aparecem antes de ações destrutivas
- [ ] Erros da API são exibidos claramente
- [ ] Formulários validam em tempo real
- [ ] Não há atrasos perceptíveis na UI
- [ ] Dados recarregam automaticamente após operações

---

## 12. Riscos e Mitigações

### 12.1 Risco: API Não Disponível
**Impacto:** Alto  
**Probabilidade:** Baixa  
**Mitigação:** 
- Implementar mensagens de erro claras
- Adicionar retry automático para falhas de rede
- Mostrar overlay de erro com botão "Tentar Novamente"

### 12.2 Risco: Sincronização de Saldos Incorreta
**Impacto:** Crítico  
**Probabilidade:** Média  
**Mitigação:**
- Testes intensivos de todos os cenários de atualização
- Sempre recarregar dados da API após operações
- Nunca calcular saldos no frontend (confiar na API)
- Validar dados antes e depois de operações

### 12.3 Risco: Performance com Muitos Dados
**Impacto:** Médio  
**Probabilidade:** Média  
**Mitigação:**
- Usar paginação em todas as listagens
- Implementar virtual scrolling se necessário
- Limitar resultados padrão (50 itens)
- Adicionar filtros para reduzir dataset

### 12.4 Risco: Validações Inconsistentes
**Impacto:** Médio  
**Probabilidade:** Baixa  
**Mitigação:**
- Seguir exatamente as validações da API
- Mostrar erros da API sem modificar
- Testar cenários de edge cases
- Documentar regras de validação

### 12.5 Risco: UX Confusa
**Impacto:** Médio  
**Probabilidade:** Baixa  
**Mitigação:**
- Seguir design system rigorosamente
- Feedback visual para todas as ações
- Mensagens claras e objetivas
- Testes com usuário final
- Documentação de uso

---

## 13. Métricas e KPIs

### 13.1 Métricas de Desenvolvimento
- **Velocidade**: Tarefas/dia
- **Qualidade**: Bugs encontrados/corrigidos
- **Cobertura**: % de funcionalidades implementadas
- **Progresso**: % de checklist de aceitação

### 13.2 Métricas de Produto
- **Tempo médio para criar transação**: < 30s
- **Taxa de erro em formulários**: < 5%
- **Tempo de resposta da UI**: < 1s
- **Taxa de conclusão de fluxos**: > 95%

### 13.3 Métricas Técnicas
- **Tempo de carregamento**: < 2s
- **FPS durante scroll**: > 30fps
- **Chamadas API por ação**: Minimizar
- **Cache hit rate**: > 80% (futuro)

---

## 14. Documentação Necessária

### 14.1 Para Desenvolvedores
- [ ] README com instruções de setup
- [ ] Guia de componentes e como usar
- [ ] Exemplos de integração com API
- [ ] Convenções de código
- [ ] Guia de troubleshooting

### 14.2 Para Usuários (Futuro)
- [ ] Manual de uso básico
- [ ] FAQ
- [ ] Tutorial interativo (primeira vez)
- [ ] Tooltips contextuais

---

## 15. Checklist de Implementação

### 15.1 Pré-Desenvolvimento
- [x] API Backend funcionando
- [x] Componentes base implementados
- [x] Design System definido
- [x] PRD aprovado
- [ ] Ambiente de desenvolvimento configurado

### 15.2 Durante Desenvolvimento
**Fase I - Layout:**
- [ ] Criar `frontend/app/layouts/base.py`
- [ ] Criar `frontend/app/layouts/sidebar.py`
- [ ] Criar `frontend/app/pages/__init__.py`
- [ ] Implementar sistema de rotas
- [ ] Implementar dark mode toggle
- [ ] Criar página 404

**Fase J - Categorias:**
- [ ] Criar `frontend/app/pages/categories.py`
- [ ] Criar `frontend/app/services/category_service.py`
- [ ] Implementar listagem
- [ ] Implementar filtros
- [ ] Implementar modal criar
- [ ] Implementar modal editar
- [ ] Implementar dialog deletar
- [ ] Integrar com API
- [ ] Testar todos os fluxos

**Fase K - Contas:**
- [ ] Criar `frontend/app/pages/accounts.py`
- [ ] Criar `frontend/app/services/account_service.py`
- [ ] Implementar cards de conta
- [ ] Implementar resumo geral
- [ ] Implementar filtros
- [ ] Implementar modal criar
- [ ] Implementar modal editar
- [ ] Implementar dialog deletar
- [ ] Integrar com API
- [ ] Testar saldos

**Fase L - Transações:**
- [ ] Criar `frontend/app/pages/transactions.py`
- [ ] Criar `frontend/app/services/transaction_service.py`
- [ ] Implementar DataTable
- [ ] Implementar resumo do período
- [ ] Implementar filtros avançados
- [ ] Implementar modal criar
- [ ] Implementar modal editar
- [ ] Implementar dialog deletar
- [ ] Implementar dialog mudar status
- [ ] Integrar com API (7 endpoints)
- [ ] Testar atualização de saldos
- [ ] Testar todos os cenários

**Fase M - Testes:**
- [ ] Testar integração end-to-end
- [ ] Corrigir bugs encontrados
- [ ] Validar regras de negócio
- [ ] Testar performance
- [ ] Testar em diferentes navegadores
- [ ] Ajustar UX conforme necessário

### 15.3 Pós-Desenvolvimento
- [ ] Code review
- [ ] Testes de aceitação
- [ ] Documentação atualizada
- [ ] Deploy em ambiente de staging
- [ ] Testes com usuário final
- [ ] Correções finais
- [ ] Deploy em produção
- [ ] Monitoramento inicial

---

## 16. Anexos

### 16.1 Endpoints API Disponíveis

**Categories:**
```
GET    /api/v1/categories
GET    /api/v1/categories/{id}
POST   /api/v1/categories
PUT    /api/v1/categories/{id}
DELETE /api/v1/categories/{id}?permanent=false
PATCH  /api/v1/categories/{id}/restore
GET    /api/v1/categories/by-type/{type}
```

**Accounts:**
```
GET    /api/v1/accounts
GET    /api/v1/accounts/active
GET    /api/v1/accounts/{id}
GET    /api/v1/accounts/{id}/balance
POST   /api/v1/accounts
PUT    /api/v1/accounts/{id}
DELETE /api/v1/accounts/{id}?permanent=false
PATCH  /api/v1/accounts/{id}/restore
```

**Transactions:**
```
GET    /api/v1/transactions
GET    /api/v1/transactions/summary
GET    /api/v1/transactions/{id}
POST   /api/v1/transactions
PUT    /api/v1/transactions/{id}
DELETE /api/v1/transactions/{id}
PATCH  /api/v1/transactions/{id}/status
```

### 16.2 Componentes Disponíveis
- Card, Button, Icon Button
- Input, Select, Date Input, Number Input
- Modal, Confirm Dialog
- Badge, Loader, Alert, Empty State
- DataTable, Simple Table
- CurrencyInput, ColorPicker, IconPicker
- Formatters (format_currency, format_date)
- Notifications (notify_success, notify_error)

### 16.3 Design Tokens
```python
# Cores
light_colors.primary    # #3B82F6
light_colors.success    # #10B981
light_colors.error      # #EF4444
light_colors.warning    # #F59E0B

# Espaçamento
spacing.xs  # 4px
spacing.sm  # 8px
spacing.md  # 16px
spacing.lg  # 24px
spacing.xl  # 32px

# Tipografia
typography.size.base  # 16px
typography.weight.semibold  # 600
```

### 16.4 Exemplos de Código

**Criar Service:**
```python
# frontend/app/services/category_service.py
import httpx
from frontend.app.config import settings

class CategoryService:
    def __init__(self):
        self.base_url = f"{settings.API_URL}{settings.API_BASE_PATH}/categories"
    
    async def get_all(self, filters=None):
        async with httpx.AsyncClient() as client:
            response = await client.get(self.base_url, params=filters)
            return response.json()
    
    async def create(self, data):
        async with httpx.AsyncClient() as client:
            response = await client.post(self.base_url, json=data)
            return response.json()
```

**Usar Componentes:**
```python
from frontend.app.components.base import create_button, create_input, Modal
from frontend.app.utils import notify_success, format_currency

# Criar botão
create_button("Salvar", on_click=save_handler, variant="primary")

# Criar input
create_input("Nome", placeholder="Digite o nome", required=True)

# Criar modal
with Modal(title="Nova Categoria") as modal:
    create_input("Nome", required=True)
    create_button("Salvar", on_click=save_handler)

modal.open()

# Notificações
notify_success("Categoria criada com sucesso!")

# Formatação
formatted = format_currency(1234.56)  # "R$ 1.234,56"
```

---

## 17. Glossário

- **MVP**: Minimum Viable Product (Produto Mínimo Viável)
- **CRUD**: Create, Read, Update, Delete
- **Soft Delete**: Exclusão lógica (marca como deletado, não remove do banco)
- **Hard Delete**: Exclusão física (remove do banco)
- **Toast**: Notificação temporária que aparece e desaparece
- **Empty State**: Estado visual quando não há dados
- **Badge**: Indicador visual pequeno (tag, status)
- **Modal**: Janela sobreposta que requer ação do usuário
- **Dialog**: Modal de confirmação simples
- **Debounce**: Atraso intencional antes de executar ação (ex: busca)
- **Loader**: Indicador visual de carregamento
- **Skeleton**: Placeholder animado enquanto carrega dados

---

## 18. Aprovações

**Product Owner**: _________________ Data: _________

**Tech Lead**: _________________ Data: _________

**Designer**: _________________ Data: _________

**Desenvolvedor**: _________________ Data: _________

---

## 19. Histórico de Versões

| Versão | Data | Autor | Alterações |
|--------|------|-------|------------|
| 1.0 | 13/10/2025 | Fernando Pedriali | Versão inicial completa |

---

**Fim do PRD - Frontend MVP - My Budgeting App**

🚀 **Status**: Pronto para Desenvolvimento  
📅 **Início Planejado**: Próxima conversa  
⏱️ **Duração Estimada**: 44 horas (5-6 dias úteis)

---

**Notas Importantes:**
1. Este PRD está alinhado com a Sprint 1 do projeto
2. Backend está 100% funcional e testado
3. Todos os componentes necessários já estão implementados
4. Design System completamente definido
5. Documentação de arquitetura disponível em diagramas Mermaid

**Próximo Passo**: Iniciar Fase I - Layout e Navegação