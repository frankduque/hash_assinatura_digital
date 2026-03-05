#!/usr/bin/env python3
"""
🌐 ASSINATURA DIGITAL - WEB APP INTERATIVO COM STREAMLIT
Interface web moderna e interativa!
"""

import streamlit as st
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.backends import default_backend
import hashlib
import time
import base64

# Configuração da página
st.set_page_config(
    page_title="Assinatura Digital - UEG",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .big-font {
        font-size:20px !important;
        font-weight: bold;
    }
    .success-box {
        padding: 20px;
        background-color: #1a3d2e;
        border-left: 5px solid #28a745;
        border-radius: 5px;
        margin: 10px 0;
    }
    .error-box {
        padding: 20px;
        background-color: #3d1a1a;
        border-left: 5px solid #dc3545;
        border-radius: 5px;
        margin: 10px 0;
    }
    .info-box {
        padding: 20px;
        background-color: #1e2130;
        border-left: 5px solid #17a2b8;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Título
st.title("🔐 Demonstração de Assinatura Digital")
st.markdown("---")

# Sidebar
st.sidebar.header("📚 Navegação")
modo = st.sidebar.radio(
    "Escolha o modo:",
    ["🏠 Início", "🔑 Gerar Chaves", "✍️ Assinar Mensagem", "✅ Verificar Assinatura", "❌ Testar Adulteração"]
)

# Inicializa session state
if 'chave_privada' not in st.session_state:
    st.session_state.chave_privada = None
if 'chave_publica' not in st.session_state:
    st.session_state.chave_publica = None
if 'mensagem' not in st.session_state:
    st.session_state.mensagem = ""
if 'assinatura' not in st.session_state:
    st.session_state.assinatura = None

# ===== MODO: INÍCIO =====
if modo == "🏠 Início":
    st.header("Demonstração de Assinatura Digital")
    
    # Aplicações práticas em cards
    st.subheader("🌍 Aplicações no Mundo Real")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="info-box">
            <h3>🌐 Internet e Web</h3>
            <ul>
                <li><b>HTTPS/SSL</b> - Sites seguros</li>
                <li><b>E-mail</b> - S/MIME e PGP</li>
                <li><b>SSH</b> - Acesso a servidores</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-box">
            <h3>💻 Software</h3>
            <ul>
                <li><b>Windows Update</b> - Verificação</li>
                <li><b>App Stores</b> - iOS, Android</li>
                <li><b>Pacotes Linux</b> - apt, yum</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="info-box">
            <h3>💳 Finanças & Documentos</h3>
            <ul>
                <li><b>PIX</b> - Transações bancárias</li>
                <li><b>Blockchain</b> - Bitcoin, Ethereum</li>
                <li><b>e-CPF</b> - Assinatura de docs</li>
                <li><b>NF-e</b> - Notas fiscais</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ===== MODO: GERAR CHAVES =====
elif modo == "🔑 Gerar Chaves":
    st.header("🔑 Passo 1: Gerar Par de Chaves RSA")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="info-box">
            <h3>🔐 Criptografia Assimétrica RSA</h3>
            <p>O algoritmo RSA utiliza um par de chaves matematicamente relacionadas:</p>
            <ul>
                <li><b>Chave Privada (🔒)</b>: Mantida em sigilo pelo titular. Utilizada para geração de assinaturas digitais.</li>
                <li><b>Chave Pública (🔓)</b>: Distribuída livremente. Utilizada para verificação de assinaturas.</li>
            </ul>
            <p>A segurança baseia-se na dificuldade computacional de fatorar números primos grandes.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-box">
            <h3>🏢 Autoridade Certificadora (CA)</h3>
            <p>Uma <b>Certification Authority (CA)</b> é uma entidade confiável que atua como terceiro de confiança para:</p>
            <ul>
                <li>Gerar e gerenciar pares de chaves criptográficas</li>
                <li>Validar a autenticidade do solicitante</li>
                <li>Associar chaves públicas a identidades verificadas</li>
                <li>Assinar digitalmente as chaves públicas</li>
                <li>Gerenciar revogação de chaves (CRL/OCSP)</li>
            </ul>
            <p><i>Exemplos: ICP-Brasil, DigiCert, Let's Encrypt</i></p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        tamanho_chave = st.selectbox(
            "Tamanho da chave:",
            [2048, 3072, 4096],
            help="2048 bits é seguro para uso geral. Chaves maiores são mais seguras mas mais lentas."
        )
    
    with col2:
        st.metric("Nível de Segurança", "Alto 🔒" if tamanho_chave >= 2048 else "Médio")
    
    if st.button("🎲 Gerar Par de Chaves", type="primary"):
        with st.spinner("Gerando chaves RSA... Isso pode levar alguns segundos."):
            # Gera chave privada
            st.session_state.chave_privada = rsa.generate_private_key(
                public_exponent=65537,
                key_size=tamanho_chave,
                backend=default_backend()
            )
            
            # Extrai chave pública
            st.session_state.chave_publica = st.session_state.chave_privada.public_key()
            
            time.sleep(0.5)  # Para efeito visual
        
        st.success("✅ Par de chaves gerado com sucesso!")
        
        # Serializa para exibição
        pem_privada = st.session_state.chave_privada.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )
        
        pem_publica = st.session_state.chave_publica.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
        
        # Mostra as chaves
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🔒 Chave Privada")
            st.code(pem_privada.decode('utf-8'), language='text')
            st.download_button(
                "📥 Baixar Chave Privada",
                pem_privada,
                "chave_privada.pem",
                "application/x-pem-file"
            )
            st.caption(f"Tamanho: {len(pem_privada)} bytes")
        
        with col2:
            st.subheader("🔓 Chave Pública")
            st.code(pem_publica.decode('utf-8'), language='text')
            st.download_button(
                "📥 Baixar Chave Pública",
                pem_publica,
                "chave_publica.pem",
                "application/x-pem-file"
            )
            st.caption(f"Tamanho: {len(pem_publica)} bytes")

# ===== MODO: ASSINAR =====
elif modo == "✍️ Assinar Mensagem":
    st.header("✍️ Passo 2: Assinar uma Mensagem")
    
    if not st.session_state.chave_privada:
        st.error("⚠️ Você precisa gerar as chaves primeiro! Vá para 'Gerar Chaves'.")
    else:
        st.info("""
        **Como funciona a assinatura?**
        
        1. Calculamos o checksum SHA256 da mensagem
        2. Criptografamos o checksum com a chave PRIVADA
        3. O resultado é a assinatura digital
        """)
        
        # Input de mensagem
        st.session_state.mensagem = st.text_area(
            "📝 Digite a mensagem para assinar:",
            value=st.session_state.mensagem or "Este é um documento importante da UEG",
            height=100
        )
        
        if st.button("✍️ Assinar Mensagem", type="primary"):
            with st.spinner("Assinando..."):
                mensagem_bytes = st.session_state.mensagem.encode('utf-8')
                
                # Calcula hash
                hash_msg = hashlib.sha256(mensagem_bytes).hexdigest()
                
                # Assina
                st.session_state.assinatura = st.session_state.chave_privada.sign(
                    mensagem_bytes,
                    padding.PSS(
                        mgf=padding.MGF1(hashes.SHA256()),
                        salt_length=padding.PSS.MAX_LENGTH
                    ),
                    hashes.SHA256()
                )
                
                time.sleep(0.3)
            
            st.success("✅ Mensagem assinada com sucesso!")
            
            # Mostra detalhes
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🔐 Checksum da Mensagem")
                st.code(hash_msg, language='text')
                st.caption("SHA256 - 256 bits (64 caracteres hex)")
            
            with col2:
                st.subheader("✍️ Assinatura Digital")
                assinatura_b64 = base64.b64encode(st.session_state.assinatura).decode('utf-8')
                st.code(assinatura_b64[:100] + "...", language='text')
                st.caption(f"Tamanho: {len(st.session_state.assinatura)} bytes")
            
            # Download
            st.download_button(
                "📥 Baixar Assinatura",
                st.session_state.assinatura,
                "mensagem.sig",
                "application/octet-stream"
            )

# ===== MODO: VERIFICAR =====
elif modo == "✅ Verificar Assinatura":
    st.header("✅ Passo 3: Verificar Assinatura")
    
    if not st.session_state.chave_publica or not st.session_state.assinatura:
        st.error("⚠️ Você precisa gerar chaves e assinar uma mensagem primeiro!")
    else:
        st.info("""
        **Como funciona a verificação?**
        
        1. Calculamos o checksum da mensagem recebida
        2. Descriptografamos a assinatura com a chave PÚBLICA (extrai o checksum original)
        3. Comparamos os dois checksums
        4. Se forem iguais → Assinatura válida ✅
        """)
        
        # Mostra dados de entrada
        st.subheader("📋 Dados para Verificação")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**✍️ Assinatura Digital:**")
            assinatura_b64 = base64.b64encode(st.session_state.assinatura).decode('utf-8')
            st.code(assinatura_b64[:80] + "...", language='text')
            st.caption(f"{len(st.session_state.assinatura)} bytes")
        
        with col2:
            st.markdown("**🔓 Chave Pública:**")
            pem_publica = st.session_state.chave_publica.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
            st.code(pem_publica.decode('utf-8')[:60] + "...", language='text')
        
        st.markdown("**📝 Mensagem Recebida:**")
        st.text_area("", value=st.session_state.mensagem, height=80, disabled=True, label_visibility="collapsed")
        
        if st.button("🔍 Verificar Assinatura", type="primary"):
            with st.spinner("Verificando..."):
                mensagem_bytes = st.session_state.mensagem.encode('utf-8')
                
                # Calcula checksum da mensagem recebida
                checksum_recalculado = hashlib.sha256(mensagem_bytes).hexdigest()
                
                try:
                    st.session_state.chave_publica.verify(
                        st.session_state.assinatura,
                        mensagem_bytes,
                        padding.PSS(
                            mgf=padding.MGF1(hashes.SHA256()),
                            salt_length=padding.PSS.MAX_LENGTH
                        ),
                        hashes.SHA256()
                    )
                    valida = True
                except Exception:
                    valida = False
                
                time.sleep(0.5)
            
            # Mostra processo de verificação
            st.subheader("🔬 Processo de Verificação")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**1️⃣ Checksum Recalculado:**")
                st.code(checksum_recalculado, language='text')
                st.caption("SHA256 da mensagem recebida")
            
            with col2:
                st.markdown("**2️⃣ Checksum Original:**")
                if valida:
                    st.code(checksum_recalculado, language='text')
                    st.caption("Extraído da assinatura com chave pública")
                else:
                    st.code("DIFERENTE ❌", language='text')
                    st.caption("Checksums não coincidem")
            
            st.markdown("**3️⃣ Comparação:**")
            
            if valida:
                st.markdown("""
                <div class="success-box">
                    <h2>✅ ASSINATURA VÁLIDA!</h2>
                    <p><strong>✓</strong> Checksums são IDÊNTICOS</p>
                    <p><strong>✓</strong> Mensagem é AUTÊNTICA</p>
                    <p><strong>✓</strong> Mensagem NÃO foi ALTERADA</p>
                    <p><strong>✓</strong> Assinada pelo dono da chave privada</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="error-box">
                    <h2>❌ ASSINATURA INVÁLIDA!</h2>
                    <p><strong>✗</strong> Checksums são DIFERENTES</p>
                    <p><strong>✗</strong> Mensagem foi ALTERADA, ou</p>
                    <p><strong>✗</strong> Assinatura é FALSA</p>
                </div>
                """, unsafe_allow_html=True)

# ===== MODO: TESTAR ADULTERAÇÃO =====
elif modo == "❌ Testar Adulteração":
    st.header("❌ Passo 4: Testar Adulteração")
    
    if not st.session_state.mensagem or not st.session_state.assinatura:
        st.error("⚠️ Complete os passos anteriores primeiro!")
    else:
        st.warning("""
        **Vamos tentar adulterar a mensagem!**
        
        Mesmo mudando apenas 1 caractere, a assinatura ficará inválida.
        Isso demonstra o **efeito avalanche** das funções hash.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📝 Mensagem Original")
            st.text_area("", value=st.session_state.mensagem, height=100, disabled=True, key="original")
            hash_original = hashlib.sha256(st.session_state.mensagem.encode('utf-8')).hexdigest()
            st.code(hash_original, language='text')
        
        with col2:
            st.subheader("🔓 Mensagem Adulterada")
            mensagem_adulterada = st.text_area(
                "",
                value=st.session_state.mensagem + "!",
                height=100,
                key="adulterada",
                help="Modifique a mensagem como quiser"
            )
            hash_adulterada = hashlib.sha256(mensagem_adulterada.encode('utf-8')).hexdigest()
            st.code(hash_adulterada, language='text')
        
        # Comparação
        if st.session_state.mensagem != mensagem_adulterada:
            diferencas = sum(1 for a, b in zip(hash_original, hash_adulterada) if a != b)
            st.metric(
                "Diferenças no hash",
                f"{diferencas}/64 caracteres",
                delta=f"{(diferencas/64*100):.1f}% diferente",
                delta_color="inverse"
            )
        
        if st.button("🔍 Tentar Verificar Mensagem Adulterada", type="primary"):
            with st.spinner("Verificando..."):
                try:
                    st.session_state.chave_publica.verify(
                        st.session_state.assinatura,
                        mensagem_adulterada.encode('utf-8'),
                        padding.PSS(
                            mgf=padding.MGF1(hashes.SHA256()),
                            salt_length=padding.PSS.MAX_LENGTH
                        ),
                        hashes.SHA256()
                    )
                    valida = True
                except Exception:
                    valida = False
                
                time.sleep(0.5)
            
            if not valida:
                st.markdown("""
                <div class="error-box">
                    <h2>❌ ADULTERAÇÃO DETECTADA!</h2>
                    <p>🛡️ <strong>A assinatura digital protegeu a integridade!</strong></p>
                    <p><strong>✓</strong> Sistema de segurança funcionou perfeitamente</p>
                    <p><strong>✓</strong> Impossível validar mensagem alterada</p>
                    <p><strong>✓</strong> Qualquer alteração é detectada</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="success-box">
                    <h2>✅ MENSAGEM ÍNTEGRA!</h2>
                    <p><strong>✓</strong> Você ajustou a mensagem de volta ao original</p>
                    <p><strong>✓</strong> Checksums coincidem novamente</p>
                    <p><strong>✓</strong> Assinatura válida</p>
                </div>
                """, unsafe_allow_html=True)

# Rodapé
st.sidebar.markdown("---")
st.sidebar.markdown("**Desenvolvido para UEG**")
st.sidebar.markdown("Segurança e Auditoria")
st.sidebar.caption("Ferramenta educacional - 2026")
