import os
import shutil
import xml.etree.ElementTree as ET
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

# ===== LÓGICA =====
def identificar_tipo(xml_path):
    """Abre o XML e identifica pelo conteúdo da tag <natOp>."""
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        for elem in root.iter():
            if elem.tag.endswith("natOp"):
                texto = elem.text.lower()
                if "remessa" in texto:
                    return "remessa"
                elif "venda" in texto:
                    return "venda"
                else:
                    return "outro"
    except Exception as e:
        log(f"⚠ Erro ao processar {xml_path}: {e}")
    return "outro"


def classificar_arquivos(pasta, pasta_saida):
    if not os.path.exists(pasta):
        messagebox.showerror("Erro", "Pasta de entrada inválida!")
        return

    if not os.path.exists(pasta_saida):
        os.makedirs(pasta_saida, exist_ok=True)

    pasta_remessa = os.path.join(pasta_saida, "Remessas")
    pasta_venda = os.path.join(pasta_saida, "Vendas")
    pasta_outros = os.path.join(pasta_saida, "Outros")

    os.makedirs(pasta_remessa, exist_ok=True)
    os.makedirs(pasta_venda, exist_ok=True)
    os.makedirs(pasta_outros, exist_ok=True)

    arquivos_processados = 0
    for arquivo in os.listdir(pasta):
        caminho_arquivo = os.path.join(pasta, arquivo)

        if not os.path.isfile(caminho_arquivo) or not arquivo.lower().endswith(".xml"):
            continue

        log(f"🔍 Analisando: {arquivo} ...")
        tipo = identificar_tipo(caminho_arquivo)

        if tipo == "remessa":
            shutil.move(caminho_arquivo, os.path.join(pasta_remessa, arquivo))
            log(f"📦 {arquivo} → Remessas")
        elif tipo == "venda":
            shutil.move(caminho_arquivo, os.path.join(pasta_venda, arquivo))
            log(f"🛒 {arquivo} → Vendas")
        else:
            shutil.move(caminho_arquivo, os.path.join(pasta_outros, arquivo))
            log(f"❓ {arquivo} → Outros")

        arquivos_processados += 1

    log(f"\n✅ Processo concluído! {arquivos_processados} arquivos classificados.")


# ===== INTERFACE =====
def escolher_entrada():
    pasta = filedialog.askdirectory()
    if pasta:
        entrada_var.set(pasta)

def escolher_saida():
    pasta = filedialog.askdirectory()
    if pasta:
        saida_var.set(pasta)

def executar():
    entrada = entrada_var.get()
    saida = saida_var.get()

    if not entrada or not saida:
        messagebox.showwarning("Atenção", "Escolha as pastas de entrada e saída!")
        return

    classificar_arquivos(entrada, saida)

def log(mensagem):
    log_box.insert(tk.END, mensagem + "\n")
    log_box.see(tk.END)


# ===== MAIN =====
janela = tk.Tk()
janela.title("Classificador de XML - Remessa / Venda")
janela.geometry("600x400")

entrada_var = tk.StringVar()
saida_var = tk.StringVar()

# Seleção de pastas
tk.Label(janela, text="Pasta de entrada:").pack(anchor="w", padx=10, pady=2)
tk.Entry(janela, textvariable=entrada_var, width=60).pack(anchor="w", padx=10)
tk.Button(janela, text="Selecionar", command=escolher_entrada).pack(anchor="w", padx=10, pady=2)

tk.Label(janela, text="Pasta de saída:").pack(anchor="w", padx=10, pady=2)
tk.Entry(janela, textvariable=saida_var, width=60).pack(anchor="w", padx=10)
tk.Button(janela, text="Selecionar", command=escolher_saida).pack(anchor="w", padx=10, pady=2)

# Botão Executar
tk.Button(janela, text="Executar", command=executar, bg="green", fg="white").pack(pady=10)

# Caixa de Log
log_box = scrolledtext.ScrolledText(janela, width=70, height=12)
log_box.pack(padx=10, pady=5)

janela.mainloop()
