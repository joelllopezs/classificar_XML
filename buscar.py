import os

# ===== CONFIGURAÇÕES =====
# Caminho da pasta onde você quer procurar
pasta = r"C:\Users\ADMIN INTERCOFFEE\INTERCOFFEE COMERCIO E INDUSTRIA LTDA\Vinicius L. Dos Santos - DsnDkjqn\Vendas"  

# Lista de números que você quer procurar nos nomes dos arquivos
numeros = [
    3411, 3579, 3593, 3675, 3681, 3683, 3685, 3687, 3689, 3701,
    3729, 3731, 3733, 3735, 3737, 3741, 3743, 3757, 3759, 3765,
    3786, 3996, 4178, 4212, 4242, 4252, 4270, 4276, 4286, 4306,
    4352, 4356, 4364, 4372, 4376, 4382, 4418, 4420, 4434, 4442,
    4470, 4476, 4478, 4480, 4482, 4484, 4486, 4488, 4490, 4492,
    4494, 4496, 4498, 4500, 4502, 4504, 4506, 4508, 4510, 4512,
    4514, 4518, 4546, 4550, 4566, 4568, 4570, 4572, 4575, 4580,
    4582, 4584, 4586, 4588, 4592, 4594, 4610, 4620, 4622, 4624,
    4626, 4634, 4644, 4650, 4654, 4658, 4668, 4674, 4676, 4682,
    4698, 4708, 4710, 4727, 4733, 4749, 4751, 4759, 4765, 4767,
    4769, 4775, 4785, 4787, 4789, 4803, 4807, 4811, 4813, 4814,
    4818, 4826, 4828, 4830, 4842, 4844, 4846, 4848, 4850, 4852,
    4854, 4856, 4858, 4860, 4862, 4864, 4866, 4868, 4870, 4872,
    4874, 4876, 4878, 4880, 4882, 4884, 4886, 4888, 4890, 4892,
    4894, 4896, 4898, 4900, 4902, 4904, 4906, 4908, 4910, 4912,
    4914, 4916, 4918, 4920, 4922, 4924, 4926, 4928, 4930, 4932,
    4934, 4936, 4938, 4940, 4942, 4944, 4946, 4948, 4950, 4952,
    4954, 4956
]

# Nome do arquivo de saída
saida = "resultados.txt"

# ==========================

def buscar_arquivos(pasta, numeros):
    encontrados = []
    for arquivo in os.listdir(pasta):
        for numero in numeros:
            if str(numero) in arquivo:
                encontrados.append(arquivo)
                break  # já achou o número, não precisa continuar
    return encontrados

if __name__ == "__main__":
    resultados = buscar_arquivos(pasta, numeros)

    # Exibir no console
    if resultados:
        print("Arquivos encontrados:")
        for r in resultados:
            print(" -", r)
    else:
        print("Nenhum arquivo encontrado com os números fornecidos.")

    # Salvar em arquivo txt
    with open(saida, "w", encoding="utf-8") as f:
        if resultados:
            f.write("Arquivos encontrados:\n")
            for r in resultados:
                f.write(r + "\n")
        else:
            f.write("Nenhum arquivo encontrado com os números fornecidos.\n")

    print(f"\n✅ Resultados salvos em '{saida}'")
