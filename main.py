# main.py
from domain.category import Category
from domain.movie import Movie
from shared.event_dispatcher import dispatcher
import application.event_handlers

# --- Criação de uma categoria ---
print("--- Criando uma nova categoria ---")
category1 = Category(name="Eletrônicos", description="Produtos eletrônicos em geral")
print(f"Categoria criada: {category1}")

for event in category1.clear_domain_events():
    dispatcher.dispatch(event)

# --- Atualização ---
print("\n--- Atualizando a categoria ---")
category1.update(name="Eletrônicos Modernos", description="Dispositivos eletrônicos de última geração")
print(f"Categoria atualizada: {category1}")

for event in category1.clear_domain_events():
    dispatcher.dispatch(event)

# --- Desativação ---
print("\n--- Desativando a categoria ---")
category1.deactivate()
print(f"Categoria desativada: {category1}")

for event in category1.clear_domain_events():
    dispatcher.dispatch(event)

# --- Ativação ---
print("\n--- Ativando a categoria ---")
category1.activate()
print(f"Categoria ativada: {category1}")

for event in category1.clear_domain_events():
    dispatcher.dispatch(event)

# --- Tentativa de desativar novamente ---
print("\n--- Tentando desativar novamente (não deve disparar evento) ---")
category1.deactivate()
print(f"Categoria desativada: {category1}")

for event in category1.clear_domain_events():
    dispatcher.dispatch(event)

# --- Testando regras de validação da Category ---
print("\n--- Testando regras de validação da Category ---")
try:
    category1.update(name="")  # Nome vazio
except ValueError as e:
    print(f"Erro ao atualizar categoria: {e}")

try:
    category1.update(name="A"*256)  # Nome muito longo
except ValueError as e:
    print(f"Erro ao atualizar categoria: {e}")

# --- Relação Movie → Category ---
print("\n--- Tentando criar um Movie com category_id inválido ---")
fake_category_id = "999"  # Categoria inexistente
try:
    if str(category1.id) != fake_category_id:
        raise ValueError(f"Categoria ID {fake_category_id} não existe")
    movie1 = Movie(title="Filme Exemplo", year=2025, category_id=fake_category_id)
except ValueError as e:
    print(f"Erro ao criar Movie: {e}")

# --- Criando um Movie válido ---
print("\n--- Criando Movie válido ---")
movie2 = Movie(title="Filme Real", year=2025, category_id=category1.id)
print(f"Movie criado: {movie2}")
