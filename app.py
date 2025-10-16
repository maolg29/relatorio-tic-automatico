from flask import Flask, render_template, request, send_file, jsonify
from pptx import Presentation
from pptx.util import Inches, Pt
from datetime import datetime
import pandas as pd
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['TEMPLATE_FOLDER'] = 'template_pptx'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max

os.makedirs('uploads', exist_ok=True)
os.makedirs('generated', exist_ok=True)
os.makedirs('template_pptx', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    try:
        cliente_nome = request.form.get('cliente_nome', 'Cliente')
        periodo = request.form.get('periodo', 'JAN-DEZ/2025')

        files = {
            'ativos_monitorados': request.files.get('ativos_monitorados'),
            'sustentacao_email': request.files.get('sustentacao_email'),
            'bitdefender': request.files.get('bitdefender'),
            'patches_vsa': request.files.get('patches_vsa'),
            'chamados_autotask': request.files.get('chamados_autotask'),
            'horas_autotask': request.files.get('horas_autotask')
        }

        evidencias = request.files.getlist('evidencias')
        dados = processar_dados(files)
        output_path = gerar_apresentacao(cliente_nome, periodo, dados, evidencias)

        return send_file(
            output_path,
            as_attachment=True,
            download_name=f'Relatorio-{cliente_nome}-{periodo.replace("/", "-")}.pptx',
            mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
        )

    except Exception as e:
        return jsonify({'error': str(e)}), 500

def processar_dados(files):
    dados = {}
    try:
        if files['ativos_monitorados']:
            df = pd.read_csv(files['ativos_monitorados'])
            dados['total_computadores'] = len(df)

        if files['sustentacao_email']:
            df = pd.read_csv(files['sustentacao_email'])
            dados['total_emails'] = df['Total_Emails'].iloc[0] if 'Total_Emails' in df.columns else 0
            dados['backup_m365_tb'] = df['Backup_TB'].iloc[0] if 'Backup_TB' in df.columns else 0
            dados['backup_exchange_gb'] = df['Backup_GB'].iloc[0] if 'Backup_GB' in df.columns else 0

        if files['bitdefender']:
            df = pd.read_csv(files['bitdefender'])
            dados['ameacas_bloqueadas'] = df['Ameaças_Bloqueadas'].sum() if 'Ameaças_Bloqueadas' in df.columns else 0

        if files['patches_vsa']:
            df = pd.read_csv(files['patches_vsa'])
            dados['patches_aprovados'] = df['Patches_Aprovados'].sum() if 'Patches_Aprovados' in df.columns else 0

        if files['chamados_autotask']:
            df = pd.read_csv(files['chamados_autotask'])
            dados['chamados_por_mes'] = df.set_index('Mês')['Total_Chamados'].to_dict() if 'Mês' in df.columns else {}
            dados['total_chamados'] = sum(dados['chamados_por_mes'].values()) if dados.get('chamados_por_mes') else 0

        if files['horas_autotask']:
            df = pd.read_csv(files['horas_autotask'])
            dados['horas_por_mes'] = df.set_index('Mês')['Total_Horas'].to_dict() if 'Mês' in df.columns else {}
            dados['total_horas'] = sum(dados['horas_por_mes'].values()) if dados.get('horas_por_mes') else 0

        return dados
    except Exception as e:
        print(f"Erro ao processar dados: {str(e)}")
        return dados

def gerar_apresentacao(cliente_nome, periodo, dados, evidencias):
    template_path = os.path.join(app.config['TEMPLATE_FOLDER'], 'Template-Relatorio-Base.pptx')

    if not os.path.exists(template_path):
        raise FileNotFoundError("Template não encontrado! Coloque o arquivo em template_pptx/Template-Relatorio-Base.pptx")

    prs = Presentation(template_path)
    atualizar_slides(prs, dados, periodo)

    if evidencias:
        inserir_evidencias(prs, evidencias)

    output_filename = f'Relatorio-{cliente_nome}-{datetime.now().strftime("%Y%m%d_%H%M%S")}.pptx'
    output_path = os.path.join('generated', output_filename)
    prs.save(output_path)

    return output_path

def atualizar_slides(prs, dados, periodo):
    try:
        if len(prs.slides) > 1:
            slide = prs.slides[1]
            for shape in slide.shapes:
                if shape.has_text_frame:
                    text = shape.text_frame.text

                    # Atualizar período
                    if 'JAN' in text and 'MAI' in text:
                        for paragraph in shape.text_frame.paragraphs:
                            if 'JAN' in paragraph.text:
                                paragraph.text = paragraph.text.replace('JAN – MAI/2025', periodo)

                    # Atualizar números (exemplo básico - você pode expandir)
                    if 'Computadores' in text:
                        for paragraph in shape.text_frame.paragraphs:
                            if '__52__' in paragraph.text:
                                paragraph.text = paragraph.text.replace('__52__', f'__{dados.get("total_computadores", 52)}__')
    except Exception as e:
        print(f"Erro ao atualizar slides: {str(e)}")

def inserir_evidencias(prs, evidencias):
    try:
        for idx, evidencia in enumerate(evidencias):
            if idx + 10 < len(prs.slides):
                slide = prs.slides[idx + 10]
                img_path = os.path.join('uploads', f'evidencia_{idx}.png')
                evidencia.save(img_path)

                left = Inches(1)
                top = Inches(2)
                width = Inches(8)
                slide.shapes.add_picture(img_path, left, top, width=width)

                os.remove(img_path)
    except Exception as e:
        print(f"Erro ao inserir evidências: {str(e)}")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
