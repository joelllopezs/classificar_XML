import os
import shutil
import xml.etree.ElementTree as ET

# ===== CONFIGURAÇÕES =====
pasta = r"C:\Users\ADMIN INTERCOFFEE\INTERCOFFEE COMERCIO E INDUSTRIA LTDA\Vinicius L. Dos Santos - DsnDkjqn\Vendas"

# Pastas de destino
pasta_remessa = os.path.join(pasta, "Remessas")
pasta_venda = os.path.join(pasta, "Vendas")
pasta_outros = os.path.join(pasta, "Outros")

os.makedirs(pasta_remessa, exist_ok=True)
os.makedirs(pasta_venda, exist_ok=True)
os.makedirs(pasta_outros, exist_ok=True)
# ==========================

def identificar_tipo(xml_path):
    """Abre o XML e identifica pelo conteúdo da tag <natOp>."""
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # Busca pela tag natOp (mesmo com namespaces)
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
        print(f"⚠ Erro ao processar {xml_path}: {e}")
    return "outro"


def classificar_arquivos(pasta):
    for arquivo in os.listdir(pasta):
        caminho_arquivo = os.path.join(pasta, arquivo)

        if not os.path.isfile(caminho_arquivo) or not arquivo.lower().endswith(".xml"):
            continue

        print(f"🔍 Analisando: {arquivo} ...")
        tipo = identificar_tipo(caminho_arquivo)

        if tipo == "remessa":
            shutil.move(caminho_arquivo, os.path.join(pasta_remessa, arquivo))
            print(f"📦 {arquivo} → Remessas")
        elif tipo == "venda":
            shutil.move(caminho_arquivo, os.path.join(pasta_venda, arquivo))
            print(f"🛒 {arquivo} → Vendas")
        else:
            shutil.move(caminho_arquivo, os.path.join(pasta_outros, arquivo))
            print(f"❓ {arquivo} → Outros")


if __name__ == "__main__":
    classificar_arquivos(pasta)
    print("\n✅ Processo concluído!")
