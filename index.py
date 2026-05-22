import streamlit as st


# Título do Aplicativo
st.title("Lista de Tarefas")

# Inicializa a lista de tarefas no session_state
if "tarefas" not in st.session_state:
    st.session_state.tarefas = []

# Campo para digitar a nova tarefa
# Adicionamos o on_change ou o botão para capturar a entrada
with st.container():
    nova_tarefa = st.text_input("O que precisa ser feito?", placeholder="Ex: Comprar leite...")
    btn_adicionar = st.button("Adicionar Tarefa")

if btn_adicionar and nova_tarefa:
    tarefa = {
        "nome": nova_tarefa,
        "concluida": False
    }
    st.session_state.tarefas.append(tarefa)
    st.rerun()

st.divider() # Linha visual para separar

# Subcabeçalho
st.subheader("Minhas tarefas")

# Listagem das tarefas
# Usamos uma cópia da lista para iterar (list()) para evitar erros ao deletar itens
for i, tarefa in enumerate(list(st.session_state.tarefas)):
    col1, col2 = st.columns([0.8, 0.2])
    
    with col1:
        # Formatação: risca o texto se estiver concluída
        label = f"~~{tarefa['nome']}~~" if tarefa["concluida"] else tarefa["nome"]
        
        # O segredo aqui é usar uma key única que não mude se a lista diminuir
        # Usamos o nome da tarefa + índice para garantir unicidade
        concluida = st.checkbox(
            label, 
            value=tarefa["concluida"], 
            key=f"check_{tarefa['nome']}_{i}" 
        )
        
        # Atualiza o estado sem recarregar a página imediatamente (melhor performance)
        st.session_state.tarefas[i]["concluida"] = concluida
        
    with col2:
        # Botão de deletar com ícone de lixeira ou 'x'
        if st.button("", key=f"del_{i}"):
            st.session_state.tarefas.pop(i)
            st.rerun()

# Rodapé informativo
if st.session_state.tarefas:
    concluidas = sum(1 for t in st.session_state.tarefas if t["concluida"])
    st.write(f"{concluidas} de {len(st.session_state.tarefas)} tarefas concluídas.")