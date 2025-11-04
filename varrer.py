import os
import csv
import shutil
import chardet

# Caminho raiz
root_dir = r"C:\\Users\\Aluno\\Documents\\Docs-GED - Copia"

# Subpastas a processar
subfolders = ["_Enviados", "_Erros"]

# Contador global de IDs
file_id = 1

for subfolder in subfolders:
    subfolder_path = os.path.join(root_dir, subfolder)

    # Percorre todas as pastas de aluno
    for aluno_dir in os.listdir(subfolder_path):
        aluno_path = os.path.join(subfolder_path, aluno_dir)
        if not os.path.isdir(aluno_path):
            continue

        # Procura o CSV dentro da pasta do aluno
        csv_files = [f for f in os.listdir(aluno_path) if f.lower().endswith(".csv")]
        if not csv_files:
            continue

        csv_path = os.path.join(aluno_path, csv_files[0])

        # Detecta a codificação do CSV
        with open(csv_path, "rb") as f:
            raw_data = f.read(4096)
            encoding = chardet.detect(raw_data)["encoding"]

        try:
            with open(csv_path, newline='', encoding=encoding, errors='ignore') as csvfile:
                reader = csv.DictReader(csvfile, delimiter=',')

                for row in reader:
                    tipo = row.get("Tipo", "").strip()
                    doc_name = os.path.basename(row.get("DocumentFileName", "")).strip()  # Ex: 00000004.PDF
                    pdf_path = os.path.join(aluno_path, doc_name)

                    if not tipo or not os.path.exists(pdf_path):
                        print(f"[AVISO] Problema no aluno {aluno_dir} - Tipo ou arquivo ausente.")
                        continue

                    # Cria a pasta do tipo se não existir
                    tipo_dir = os.path.join(root_dir, tipo)
                    os.makedirs(tipo_dir, exist_ok=True)

                    # Cria nome do novo arquivo com ID (ex: 001_00000004.PDF)
                    novo_nome = f"{file_id:03d}_{doc_name}"
                    destino = os.path.join(tipo_dir, novo_nome)

                    # Move o arquivo
                    shutil.move(pdf_path, destino)
                    print(f"Movido: {pdf_path} -> {destino}")

                    file_id += 1  # incrementa o ID global

            # Após processar tudo, remove CSV e pasta do aluno
            os.remove(csv_path)
            shutil.rmtree(aluno_path, ignore_errors=True)
            print(f"🧹 Pasta removida: {aluno_path}")

        except Exception as e:
            print(f"[ERRO] Falha ao processar {aluno_path}: {e}")
