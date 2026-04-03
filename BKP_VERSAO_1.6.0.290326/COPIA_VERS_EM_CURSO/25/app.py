import streamlit as st
from new_criteria_corrected import CRITERIA_LIST
from game_logic import generate_unique_problem

# Inicialização do estado
if 'jogo_ativo' not in st.session_state:
    st.session_state.jogo_ativo = False
    st.session_state.codigo_secreto = None
    st.session_state.criterios = []
    st.session_state.tentativas = 0
    st.session_state.historico = []

# Título
st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>TURING MACHINE SIMPLIFICADO</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>Descubra o código secreto usando lógica!</h3>", unsafe_allow_html=True)
st.markdown("---")

# Seletor de dificuldade
if not st.session_state.jogo_ativo:
    st.subheader("Escolha seu nível de desafio:")
    dificuldade = st.radio(
        "Nível",
        options=["Fácil", "Médio", "Difícil"],
        format_func=lambda x: {
            "Fácil": "Fácil → Todas as pistas",
            "Médio": "Médio → Algumas pistas ocultas",
            "Difícil": "Difícil → Poucas pistas"
        }[x]
    )

    if st.button("Iniciar Jogo!"):
        nivel_map = {"Fácil": "easy", "Médio": "medium", "Difícil": "hard"}
        nivel = nivel_map[dificuldade]
        codigo, verifier_map = generate_unique_problem(nivel)
        criterios = list(verifier_map.values())

        st.session_state.jogo_ativo = True
        st.session_state.codigo_secreto = codigo
        st.session_state.criterios = criterios
        st.session_state.tentativas = 0
        st.session_state.historico = []
        st.rerun()

# Jogo ativo
else:
    st.success(f"🎯 Tentativas: {st.session_state.tentativas}")
    st.markdown("### 🔍 Pistas Lógicas:")
    for i, c in enumerate(st.session_state.criterios):
        desc = c["desc"].upper()
        desc = desc.replace("AZUL", "**▲**")
        desc = desc.replace("AMARELO", "**■**")
        desc = desc.replace("ROXO", "**●**")
        st.markdown(f"- **Máquina {chr(65+i)}**: {desc}")

    st.markdown("### 📝 Seu palpite:")
    col1, col2, col3 = st.columns(3)
    with col1:
        a = st.number_input("▲", min_value=1, max_value=5, step=1, key="a")
    with col2:
        b = st.number_input("■", min_value=1, max_value=5, step=1, key="b")
    with col3:
        c = st.number_input("●", min_value=1, max_value=5, step=1, key="c")

    if st.button("Verificar"):
        palpite = (int(a), int(b), int(c))
        st.session_state.tentativas += 1

        # Verificação
        resultados = []
        for crit in st.session_state.criterios:
            res = crit["func"](palpite)
            resultados.append((crit["desc"], res))

        # Armazena histórico
        st.session_state.historico.append({
            "palpite": palpite,
            "resultados": resultados
        })

        # Mostra resultados
        with st.expander("✅ Resultados da Verificação", expanded=True):
            for desc, res in resultados:
                emoji = "🟢 VERDADEIRO" if res else "🔴 FALSO"
                desc = desc.upper().replace("AZUL", "**▲**").replace("AMARELO", "**■**").replace("ROXO", "**●**")
                st.markdown(f"- {emoji}: {desc}")

        # Verifica se acertou
        if palpite == st.session_state.codigo_secreto:
            plural = "verificação" if st.session_state.tentativas == 1 else "verificações"
            st.balloons()
            st.success(f"🎉 PARABÉNS! VOCÊ DESCOBRIU O CÓDIGO EM {st.session_state.tentativas} {plural}!")
            st.session_state.jogo_ativo = False
            st.button("Jogar Novamente")

    # Histórico
    if st.session_state.historico:
        st.markdown("### 📜 Histórico de Tentativas")
        for i, h in enumerate(st.session_state.historico):
            with st.expander(f"Tentativa {i+1}: {h['palpite']}"):
                for desc, res in h['resultados']:
                    emoji = "🟢" if res else "🔴"
                    desc = desc.upper().replace("AZUL", "**▲**").replace("AMARELO", "**■**").replace("ROXO", "**●**")
                    st.markdown(f"{emoji} {desc}")

    # Botão de desistir
    if st.button("Desistir"):
        st.warning(f"💔 Você desistiu! O código era: **{st.session_state.codigo_secreto}**")
        st.session_state.jogo_ativo = False
        st.button("Tentar Novamente")

# Rodapé
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>Turing Machine Simplificado v16.0 - AACF</p>", unsafe_allow_html=True)