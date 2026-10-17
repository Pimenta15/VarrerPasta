# VarrerPasta

Script em Python que **organiza documentos digitalizados por tipo**. Ele percorre as pastas de cada pessoa, lê o CSV de índice que acompanha os arquivos, move cada PDF para uma pasta com o nome do seu tipo de documento (renomeando com um ID sequencial) e, ao final, limpa as pastas já processadas.

## Como funciona

```
raiz/
├── _Enviados/
│   └── <pasta da pessoa>/
│       ├── indice.csv          # colunas: Tipo, DocumentFileName
│       ├── 00000004.PDF
│       └── ...
└── _Erros/
    └── ...
```

Depois de rodar:

```
raiz/
├── RG/
│   ├── 001_00000004.PDF
│   └── ...
├── Comprovante de residência/
│   └── ...
└── ...
```

1. Percorre as subpastas `_Enviados` e `_Erros`.
2. Em cada pasta de pessoa, encontra o CSV e detecta a codificação automaticamente com `chardet`.
3. Para cada linha, move o PDF para a pasta do seu `Tipo`, com prefixo de ID (`001_`, `002_`...).
4. Remove o CSV e a pasta já processada; registra avisos e erros no terminal.

## Como usar

```bash
pip install chardet
# ajuste a variável root_dir no início de varrer.py
python varrer.py
```

> ⚠️ O script **move** os arquivos e **apaga** as pastas processadas. Rode primeiro em uma cópia.

## Tecnologias

Python · `os` · `shutil` · `csv` · `chardet`

---

Feito por [João Pedro Pimenta](https://www.linkedin.com/in/joao-pedro-pimenta/).
