# 🔐 Hash e Assinatura Digital - Demonstrações Interativas

Projeto educacional desenvolvido para a disciplina de Segurança e Auditoria de Sistemas da UEG, demonstrando conceitos fundamentais de criptografia através de aplicações práticas e interativas.

## 📚 Estrutura do Projeto

### 1️⃣ Cálculo de Hash
Exemplos didáticos demonstrando aplicações práticas de funções hash:

- **exemplo1_senha.py** - Verificação de senhas com SHA256
- **exemplo2_deteccao_alteracao.py** - Detecção de alterações em documentos
- **exemplo3_deduplicacao.py** - Identificação de arquivos duplicados
- **exemplo5_tamanho_fixo.py** - Demonstração de tamanho fixo dos hashes

**Conceitos abordados:**
- Hash como "impressão digital" de dados
- Aplicações em senhas, integridade e deduplicação
- Propriedades: determinístico, tamanho fixo, unidirecional

### 2️⃣ Verificação de Checksum
Validação de integridade de arquivos através de checksum:

- **verificar_checksum.py** - Script simplificado para verificar SHA256 de executáveis
- **python-3.14.3-amd64.exe** - Arquivo de exemplo para validação

**Conceitos abordados:**
- Checksum como verificação de integridade
- Detecção de corrupção ou adulteração
- SHA256 para validação de downloads

### 3️⃣ Assinatura Digital
Aplicação web interativa demonstrando o ciclo completo de assinatura digital:

- **demo_webapp_streamlit.py** - Interface web completa
- **rodar.bat** - Script para executar a aplicação

**Funcionalidades:**
1. 🔑 **Gerar Chaves RSA** - Criação de par de chaves pública/privada
2. ✍️ **Assinar Mensagem** - Assinatura digital com chave privada
3. ✅ **Verificar Assinatura** - Validação com chave pública
4. ❌ **Testar Adulteração** - Demonstração de detecção de alterações

**Conceitos abordados:**
- Criptografia assimétrica (RSA)
- Autoridades Certificadoras (CA)
- Autenticidade e integridade
- Não-repúdio

## 🚀 Como Executar

### Pré-requisitos
```bash
pip install -r requirements.txt
```

### Executar Exemplos de Hash
```bash
python 1_calculo_hash/exemplo1_senha.py
python 1_calculo_hash/exemplo2_deteccao_alteracao.py
python 1_calculo_hash/exemplo3_deduplicacao.py
python 1_calculo_hash/exemplo5_tamanho_fixo.py
```

### Verificar Checksum
```bash
cd 2_checksum
python verificar_checksum.py
```

### Assinatura Digital (Interface Web)
```bash
cd 3_assinatura_digital
streamlit run demo_webapp_streamlit.py
# ou simplesmente execute: rodar.bat
```

## 🌍 Aplicações no Mundo Real

### 🌐 Internet e Web
- **HTTPS/SSL/TLS** - Certificados digitais protegem conexões web
- **E-mail seguro** - S/MIME e PGP para e-mails criptografados
- **SSH** - Autenticação segura em servidores

### 💻 Software
- **Windows Update** - Verificação de integridade de atualizações
- **App Stores** - iOS, Android, Steam validam assinaturas
- **Pacotes Linux** - apt, yum verificam autenticidade

### 💳 Finanças e Documentos
- **PIX** - Transações bancárias assinadas digitalmente
- **Blockchain** - Bitcoin e Ethereum usam assinaturas digitais
- **e-CPF/e-CNPJ** - ICP-Brasil para assinatura de documentos
- **NF-e** - Notas fiscais eletrônicas

## 🛠️ Tecnologias Utilizadas

- **Python 3.x** - Linguagem base
- **Streamlit** - Interface web interativa
- **cryptography** - Biblioteca criptográfica
- **hashlib** - Funções hash nativas do Python

## 📖 Conceitos-Chave

### Hash vs Checksum
- **Hash**: Função matemática unidirecional que gera "impressão digital" de dados
- **Checksum**: Aplicação específica de hash para verificação de integridade

### Assinatura Digital
1. Calcula-se o checksum da mensagem
2. Checksum é criptografado com chave privada
3. Resultado é a assinatura digital
4. Qualquer um pode verificar com a chave pública

### Criptografia Assimétrica
- **Chave Privada (🔒)**: Secreta, usada para assinar
- **Chave Pública (🔓)**: Pública, usada para verificar
- Baseada em problemas matemáticos difíceis (fatoração de primos grandes)

## 🎓 Objetivos Educacionais

Este projeto visa proporcionar compreensão prática sobre:
- Como funciona a verificação de integridade de dados
- Por que downloads devem ter checksums verificados
- Como assinaturas digitais garantem autenticidade
- Como certificados digitais protegem a navegação web
- Por que HTTPS é essencial para segurança online

## 📝 Licença

Projeto educacional desenvolvido para fins acadêmicos na UEG.

## 👨‍💻 Autor

Desenvolvido como material didático para a disciplina de Segurança e Auditoria de Sistemas.

---

**⚠️ Aviso**: Este é um projeto educacional. As implementações são simplificadas para fins didáticos. Em ambientes de produção, utilize bibliotecas e ferramentas especializadas com toda a infraestrutura de segurança necessária.
