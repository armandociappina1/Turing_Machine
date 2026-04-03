import streamlit as st
from new_criteria import CRITERIA_LIST
from game_logic import generate_unique_problem

# Ícones coloridos e grandes via HTML
# AI: https://claude.ai/chat/777cd80c-dd32-4db0-8631-1f9d350ac044
# AI: https://chat.qwen.ai/c/fd154875-d40b-4944-ae6d-c91e184392de
# VERSAO: 1.6.1 - AACF armandociappina@gmail.com
AZUL   = "<span style='color:#1E90FF; font-size:1.3em;'>▲</span>"
VERDE  = "<span style='color:#22C55E; font-size:1.3em;'>■</span>"
VERM   = "<span style='color:#EF4444; font-size:1.3em;'>●</span>"

def formatar(desc):
    desc = desc.upper()
    desc = desc.replace("AZUL", AZUL)
    desc = desc.replace("VERDE", VERDE)
    desc = desc.replace("VERMELHO", VERM)
    return desc

# Inicialização do estado
if 'jogo_ativo' not in st.session_state:
    st.session_state.jogo_ativo = False
    st.session_state.codigo_secreto = None
    st.session_state.criterios = []
    st.session_state.tentativas = 0
    st.session_state.historico = []
    st.session_state.modo_jogo = None

# Título
st.markdown("<h1 style='text-align: center; color: #FF4B4B;'>TURING MACHINE SIMPLIFICADO</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center;'>Descubra o código secreto usando lógica!</h3>", unsafe_allow_html=True)

# Legenda dos ícones
st.markdown(
    f"<p style='text-align:center; font-size:1.5em;'>"
    f"{AZUL} Azul &nbsp;&nbsp; {VERDE} Verde &nbsp;&nbsp; {VERM} Vermelho"
    f"</p>",
    unsafe_allow_html=True
)
st.markdown("---")

# Tela inicial
if not st.session_state.jogo_ativo:
    st.subheader("Escolha seu modo de jogo:")
    modo = st.radio(
        "Modo",
        options=["logica", "desafio"],
        format_func=lambda x: {
            "logica": "Modo Lógica → Encontre qualquer solução válida",
            "desafio": "Modo Desafio → Encontre o código secreto exato"
        }[x]
    )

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
        st.session_state.modo_jogo = modo
        st.rerun()

# Jogo ativo
else:
    modo_label = "🧠 Modo Lógica" if st.session_state.modo_jogo == "logica" else "🎯 Modo Desafio"
    st.info(f"{modo_label} &nbsp;|&nbsp; Tentativas: **{st.session_state.tentativas}**")

    st.markdown("### 🔍 Pistas Lógicas:")
    for i, c in enumerate(st.session_state.criterios):
        desc_fmt = formatar(c["desc"])
        st.markdown(
            f"<div style='margin-bottom:6px;'>• <b>Máquina {chr(65+i)}:</b> {desc_fmt}</div>",
            unsafe_allow_html=True
        )

    st.markdown("### 📝 Seu palpite:")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"<div style='text-align:center; font-size:1.8em;'>{AZUL}</div>", unsafe_allow_html=True)
        a = st.number_input("Azul ▲", min_value=1, max_value=5, step=1, key="a", label_visibility="collapsed")
    with col2:
        st.markdown(f"<div style='text-align:center; font-size:1.8em;'>{VERDE}</div>", unsafe_allow_html=True)
        b = st.number_input("Verde ■", min_value=1, max_value=5, step=1, key="b", label_visibility="collapsed")
    with col3:
        st.markdown(f"<div style='text-align:center; font-size:1.8em;'>{VERM}</div>", unsafe_allow_html=True)
        c = st.number_input("Vermelho ●", min_value=1, max_value=5, step=1, key="c", label_visibility="collapsed")

    if st.button("Verificar"):
        palpite = (int(a), int(b), int(c))
        st.session_state.tentativas += 1

        # Verificação das máquinas
        resultados = []
        todas_verdadeiras = True
        for crit in st.session_state.criterios:
            res = crit["func"](palpite)
            if not res:
                todas_verdadeiras = False
            resultados.append((crit["desc"], res))

        # Armazena histórico
        st.session_state.historico.append({
            "palpite": palpite,
            "resultados": resultados
        })

        # Mostra resultados das máquinas
        with st.expander("✅ Resultados da Verificação", expanded=True):
            for desc, res in resultados:
                emoji = "🟢 VERDADEIRO" if res else "🔴 FALSO"
                desc_fmt = formatar(desc)
                st.markdown(f"<div style='margin-bottom:4px;'>{emoji}: {desc_fmt}</div>", unsafe_allow_html=True)

        plural = "verificação" if st.session_state.tentativas == 1 else "verificações"

        # Lógica de vitória por modo
        if st.session_state.modo_jogo == "logica":
            if todas_verdadeiras:
                st.balloons()
                st.success(f"🎉 PARABÉNS! VOCÊ ENCONTROU UMA SOLUÇÃO VÁLIDA EM {st.session_state.tentativas} {plural}!")
                st.session_state.jogo_ativo = False
                st.button("Jogar Novamente")
        else:  # modo desafio
            if palpite == st.session_state.codigo_secreto:
                st.balloons()
                st.success(f"🎉 PARABÉNS! VOCÊ DESCOBRIU O CÓDIGO SECRETO EM {st.session_state.tentativas} {plural}!")
                st.session_state.jogo_ativo = False
                st.button("Jogar Novamente")
            elif todas_verdadeiras:
                st.warning("⚠️ Seu palpite satisfaz todas as máquinas, mas ainda não é o código secreto. Continue refinando!")

    # Histórico
    if st.session_state.historico:
        st.markdown("### 📜 Histórico de Tentativas")
        for i, h in enumerate(st.session_state.historico):
            with st.expander(f"Tentativa {i+1}: {h['palpite']}"):
                for desc, res in h['resultados']:
                    emoji = "🟢" if res else "🔴"
                    desc_fmt = formatar(desc)
                    st.markdown(f"<div style='margin-bottom:4px;'>{emoji} {desc_fmt}</div>", unsafe_allow_html=True)

    # Botão de desistir
    if st.session_state.jogo_ativo:
        if st.button("Desistir"):
            st.warning(f"💔 Você desistiu! O código era: **{st.session_state.codigo_secreto}**")
            st.session_state.jogo_ativo = False
            st.button("Tentar Novamente")

# Rodapé
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>Turing Machine Simplificado VERSAO: 1.6.0 - AACF armandociappina@gmail.com</p>", unsafe_allow_html=True)
