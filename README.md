# 📊 Gerador Automático de Relatórios TIC - SLTECH

Sistema web para geração automática de relatórios PowerPoint personalizados para clientes.

## 🚀 O que este sistema faz?

Transforma dados de múltiplas fontes (CSV/Excel) em relatórios PowerPoint profissionais e padronizados, economizando horas de trabalho manual a cada relatório.

---

## ⚡ Instalação Rápida

### Pré-requisitos
- Python 3.11 ou superior
- Git
- Conta no GitHub (grátis)
- Conta no Railway (grátis)

### Passo 1: Instalar Python
1. Baixe em: https://www.python.org/downloads/
2. **⚠️ IMPORTANTE:** Marque "Add Python to PATH" durante a instalação!
3. Verifique: abra o CMD e digite `python --version`

### Passo 2: Instalar Git
1. Baixe em: https://git-scm.com/download/win
2. Instale com as opções padrão
3. Verifique: abra o CMD e digite `git --version`

### Passo 3: Preparar o Projeto
1. Extraia este ZIP para uma pasta (ex: Documentos/relatorio-tic-automatico)
2. **CRUCIAL:** Coloque seu template PowerPoint em:
   ```
   template_pptx/Template-Relatorio-Base.pptx
   ```

### Passo 4: Testar Localmente (Opcional mas Recomendado)
```bash
# Abra o CMD na pasta do projeto
pip install -r requirements.txt
python app.py
```
Acesse: http://localhost:5000

---

## 🌐 Deploy no Railway (Hospedagem Grátis)

### Passo 1: Configurar Git
Abra o CMD na pasta do projeto e execute:
```bash
git init
git add .
git commit -m "Initial commit - Gerador de Relatórios"
```

### Passo 2: Criar Repositório no GitHub
1. Acesse: https://github.com
2. Clique no "+" → "New repository"
3. Nome: `relatorio-tic-automatico`
4. Deixe PUBLIC
5. NÃO marque "Add README"
6. Clique "Create repository"

### Passo 3: Enviar Código para o GitHub
Copie os comandos que o GitHub mostrar (algo como):
```bash
git remote add origin https://github.com/SEU-USUARIO/relatorio-tic-automatico.git
git branch -M main
git push -u origin main
```

### Passo 4: Deploy no Railway
1. Acesse: https://railway.app
2. Clique em "Login" → "Login with GitHub"
3. Autorize o Railway
4. Clique em "New Project"
5. Selecione "Deploy from GitHub repo"
6. Escolha `relatorio-tic-automatico`
7. Aguarde o deploy (3-5 minutos)
8. Vá em "Settings" → "Networking" → "Generate Domain"
9. **Pronto!** Copie o link gerado

---

## 📝 Formato dos Arquivos CSV

Todos os CSVs devem ser salvos como **CSV UTF-8** no Excel.

### ativos.csv
```csv
Localização,Hostname,SO,RAM_GB
SP,DESK001,Windows 11,16
SC,DESK002,Windows 10,8
```

### emails.csv
```csv
Total_Emails,Backup_TB,Backup_GB
47,2.4,7.92
```

### bitdefender.csv
```csv
Data,Ameaças_Bloqueadas
2025-01,150
2025-02,200
```

### patches.csv
```csv
Patch_Nome,Criticidade,Patches_Aprovados
MS-2025-001,Crítico,25
MS-2025-002,Importante,50
```

### chamados.csv
```csv
Mês,Total_Chamados
Janeiro,45
Fevereiro,52
```

### horas.csv
```csv
Mês,Total_Horas
Janeiro,120.5
Fevereiro,135.2
```

**Veja exemplos completos na pasta `exemplos_csv/`**

---

## 🎯 Como Usar a Aplicação

1. Acesse o link da sua aplicação (Railway ou local)
2. Preencha o nome do cliente e período
3. Faça upload dos arquivos CSV nos campos correspondentes
4. (Opcional) Adicione prints de evidência
5. Clique em "Gerar Relatório"
6. Aguarde o download automático do PowerPoint!

---

## 🔧 Customização

### Alterar o Template PowerPoint
1. Edite seu arquivo PowerPoint base
2. Salve como `Template-Relatorio-Base.pptx`
3. Substitua em `template_pptx/`
4. Se já fez deploy, faça commit:
```bash
git add template_pptx/Template-Relatorio-Base.pptx
git commit -m "Atualizar template"
git push
```

### Modificar a Lógica de Processamento
Edite o arquivo `app.py`, especificamente as funções:
- `processar_dados()` - Para adicionar novos campos
- `atualizar_slides()` - Para modificar como os dados são inseridos

---

## ❓ Resolução de Problemas

### ❌ "Template não encontrado"
**Causa:** Template não está na pasta correta
**Solução:** Verifique se está em `template_pptx/Template-Relatorio-Base.pptx`

### ❌ Erro ao processar CSV
**Causa:** Colunas com nomes incorretos ou formato errado
**Solução:** 
- Confira os nomes das colunas (exatos, com acentos!)
- Salve como "CSV UTF-8" no Excel
- Compare com os exemplos em `exemplos_csv/`

### ❌ Aplicação não abre no Railway
**Solução:** 
- Aguarde 5-10 minutos após o primeiro deploy
- Verifique os logs no painel do Railway
- Confirme que todos os arquivos foram enviados ao GitHub

### ❌ "Python não é reconhecido" no CMD
**Solução:** 
- Desinstale o Python
- Reinstale marcando "Add Python to PATH"
- Reinicie o computador

---

## 📊 Estrutura do Projeto

```
relatorio-tic-automatico/
├── app.py                   # Aplicação Flask principal
├── requirements.txt         # Dependências Python
├── Procfile                # Config Railway/Heroku
├── runtime.txt             # Versão Python
├── railway.json            # Config Railway
├── .gitignore              # Arquivos ignorados
├── README.md               # Esta documentação
├── INSTALACAO.txt          # Guia rápido
├── templates/
│   └── index.html         # Interface web
├── template_pptx/
│   └── Template-Relatorio-Base.pptx  # SEU TEMPLATE
├── exemplos_csv/          # Exemplos de formato
│   ├── ativos.csv
│   ├── emails.csv
│   ├── bitdefender.csv
│   ├── patches.csv
│   ├── chamados.csv
│   └── horas.csv
├── uploads/               # Temporário (auto-criado)
└── generated/             # Relatórios gerados
```

---

## 📞 Suporte

Para problemas técnicos:
1. Verifique se seguiu todos os passos exatamente
2. Consulte a seção "Resolução de Problemas"
3. Verifique os logs do Railway se estiver hospedado
4. Execute localmente para debug: `python app.py`

---

## 📄 Licença

Uso interno da SLTECH. Todos os direitos reservados.

---

## ✨ Desenvolvido por

Sistema criado com Perplexity AI
Data: Outubro 2025

**Boa sorte com seu projeto!** 🚀
