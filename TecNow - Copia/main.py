import crud


def menu_principal():
    while True:
        print("\n====== LOCADORA PC v0.1 ======")
        print("1 - Clientes")
        print("2 - Equipamentos")
        print("3 - Aluguéis")
        print("4 - Manutenções")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        # CLIENTES
        if opcao == "1":
            while True:
                print("\n--- CLIENTES ---")
                print("1 - Adicionar")
                print("2 - Listar")
                print("3 - Editar")
                print("4 - Excluir")
                print("0 - Voltar")

                op = input("Opção: ").strip()

                if op == "1":
                    crud.adicionar_cliente()
                elif op == "2":
                    crud.listar_clientes()
                elif op == "3":
                    crud.editar_cliente()
                elif op == "4":
                    crud.excluir_cliente()
                elif op == "0":
                    break

        # EQUIPAMENTOS
        elif opcao == "2":
            while True:
                print("\n--- EQUIPAMENTOS ---")
                print("1 - Adicionar")
                print("2 - Listar")
                print("3 - Editar")
                print("4 - Excluir")
                print("0 - Voltar")

                op = input("Opção: ").strip()

                if op == "1":
                    crud.adicionar_equipamento()
                elif op == "2":
                    crud.listar_equipamentos()
                elif op == "3":
                    crud.editar_equipamento()
                elif op == "4":
                    crud.excluir_equipamento()
                elif op == "0":
                    break

        # ALUGUÉIS
        elif opcao == "3":
            while True:
                print("\n--- ALUGUÉIS ---")
                print("1 - Adicionar")
                print("2 - Listar")
                print("3 - Editar")
                print("4 - Excluir")
                print("0 - Voltar")

                op = input("Opção: ").strip()

                if op == "1":
                    crud.adicionar_aluguel()
                elif op == "2":
                    crud.listar_alugueis()
                elif op == "3":
                    crud.editar_aluguel()
                elif op == "4":
                    crud.excluir_aluguel()
                elif op == "0":
                    break

        # MANUTENÇÕES
        elif opcao == "4":
            while True:
                print("\n--- MANUTENÇÕES ---")
                print("1 - Adicionar")
                print("2 - Listar")
                print("3 - Editar")
                print("4 - Excluir")
                print("0 - Voltar")

                op = input("Opção: ").strip()

                if op == "1":
                    crud.adicionar_manutencao()
                elif op == "2":
                    crud.listar_manutencoes()
                elif op == "3":
                    crud.editar_manutencao()
                elif op == "4":
                    crud.excluir_manutencao()
                elif op == "0":
                    break

        elif opcao == "0":
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu_principal()