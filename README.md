# Sistema de Gerenciamento de Categorias e Filmes com Event Sourcing Simples

Este projeto demonstra como aplicar **Domain-Driven Design (DDD)** em Python, com entidades `Category` e `Movie`, validações de regras de negócio, eventos de domínio e handlers.

---

## Por que as regras estão no domínio?

- **Validação e regras de negócio estão nas entidades**:
  - `__post_init__` para validação inicial.
  - Métodos como `update`, `activate`, `deactivate` para alterações de estado.
- **Controladores HTTP ou scripts** apenas chamam métodos do domínio; **não contêm lógica de negócio**.
- Isso garante que as regras sejam aplicadas **sempre**, independente da interface de acesso.

---

## Passo a passo da `Category`

### 1. Criação de uma categoria
```python
category = Category(name="Eletrônicos", description="Produtos eletrônicos")
print(category)

# Output: Category(id=1, name='Eletrônicos', is_active=True) [LOG] Categoria Criada: Eletrônicos (ID: <uuid>)
```

### 2. Atualização da Categoria
```python
category1.update(name="Eletrônicos Modernos" description="Dispositivos eletrônicos de última geração")
print(category1)

# Output: Categoria atualizada: Eletrônicos Modernos | Dispositivos eletrônicos de última geração (True) [LOG] Categoria Atualizada: ID <uuid> | Nome:'Eletrônicos' -> 'Eletrônicos Modernos'
```

### 3. Desativação da Categoria
```python
category1.deactivate()
print(category1)

# Output: Categoria desativada: Eletrônicos Modernos | Dispositivos eletrônicos de última geração (False) [NOTIFICATION] Categoria ID <uuid> foi desativada. Notificar administradores.
```

### 4. Ativação da Categoria
```python
category1.activate()
print(category1)

# Output: Categoria ativada: Eletrônicos Modernos | Dispositivos eletrônicos de última geração (True) [SEARCH_INDEX] Categoria ID <uuid> ativada. Atualizar índice de busca.
```

## Sem framework ≠ gambiarra

Mesmo sem um framework web completo, aplicamos princípios de DDD:

- Camadas claras: domínio, aplicação, interface

- Responsabilidades definidas: entidades cuidam das regras, handlers cuidam dos eventos

- Código testável e robusto

## Fluxo de eventos
```python
Category / Movie
      │
      ▼
  Geração de Evento
      │
      ▼
Dispatcher
      │
      ▼
Handlers (print / notificações / atualização de índices)
```

## Observações sobre persistência

Atualmente usamos JsonRepo para salvar entidades, mas pode ser substituído por SQLite ou outro banco sem alterar as entidades Category ou Movie, mostrando flexibilidade e separação de responsabilidades.

## Possíveis extensões

Podemos adicionar:

- Persistência em SQLite

- Testes unitários com unittest

- API HTTP usando FastAPI ou Flask, mantendo a arquitetura baseada em DDD

## Como executar

Clone o projeto:
```python
git clone <repo_url>
cd project
```

Execute o script principal:
```python
python main.py
```

## Resumo das funcionalidades utilizadas

### 1. @static method
- Permite criar métodos de uma classe que não dependem da instância (self).

- Usado para validações ou funções auxiliares que pertencem conceitualmente à classe, mas não acessam atributos da instância.

### 2. dataclasses
- Facilita a criação de classes que armazenam dados, evitando escrever muito código boilerplate (__init__, __repr__, __eq__).

- Exemplo: Category e Movie foram implementadas como dataclasses para simplificar a definição de atributos.

### 3. Eventos de Domínio

- Conceito do Domain-Driven Design (DDD): cada entidade pode disparar eventos quando algo importante acontece.

- Exemplo: CategoryCreated, CategoryUpdated, CategoryActivated, CategoryDeactivated.

- Os eventos são capturados por handlers que podem registrar logs, enviar notificações ou atualizar índices de busca.

### 4. Decoradores

- Permitem modificar o comportamento de funções ou métodos de forma reutilizável.

- Exemplo: @staticmethod é um decorador.

- Outros decoradores podem ser criados para logging, validações ou controle de acesso.

### 5. Domain-Driven Design (DDD)

- Coloca as regras de negócio dentro das entidades, não nos controladores HTTP ou interfaces.

Benefícios:

- Garantia de integridade das regras independentemente da interface.

- Separação de responsabilidades: domínio, aplicação, infraestrutura.

- Código mais testável e flexível, permitindo trocar persistência (JSON, SQLite, etc.) sem alterar o domínio.