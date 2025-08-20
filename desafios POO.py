class Livro:
    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = True
    
    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            return f"Livro '{self.titulo}' emprestado com sucesso!"
        else:
            return f"Erro: O livro '{self.titulo}' já está emprestado."
    
    def devolver(self):
        if not self.disponivel:
            self.disponivel = True
            return f"Livro '{self.titulo}' devolvido com sucesso!"
        else:
            return f"Erro: O livro '{self.titulo}' já estava disponível."
    
    def __str__(self):
        status = "Disponível" if self.disponivel else "Indisponível (Emprestado)"
        return f"'{self.titulo}' por {self.autor} ({self.ano_publicacao}) - {status}"

class Biblioteca:
    def __init__(self):
        self.livros = []
    
    def adicionar_livro(self, livro):
        self.livros.append(livro)
        return f"Livro '{livro.titulo}' adicionado à biblioteca."
    
    def remover_livro(self, titulo):
        """Desafio 2: Remove um livro pelo título"""
        for i, livro in enumerate(self.livros):
            if livro.titulo.lower() == titulo.lower():
                livro_removido = self.livros.pop(i)
                return f"Livro '{livro_removido.titulo}' removido com sucesso."
        return f"Erro: Livro '{titulo}' não encontrado na biblioteca."
    
    def listar_livros(self):
        if not self.livros:
            print("A biblioteca está vazia.")
            return
        
        print("\n" + "="*60)
        print("TODOS OS LIVROS DA BIBLIOTECA")
        print("="*60)
        for i, livro in enumerate(self.livros, 1):
            print(f"{i}. {livro}")
    
    def listar_livros_disponiveis(self):
        livros_disponiveis = [livro for livro in self.livros if livro.disponivel]
        
        if not livros_disponiveis:
            print("Não há livros disponíveis no momento.")
            return
        
        print("\n" + "="*50)
        print("LIVROS DISPONÍVEIS PARA EMPRÉSTIMO")
        print("="*50)
        for i, livro in enumerate(livros_disponiveis, 1):
            print(f"{i}. '{livro.titulo}' por {livro.autor}")
    
    def contar_livros(self):
        """Desafio 1: Conta quantos livros estão disponíveis e emprestados"""
        disponiveis = sum(1 for livro in self.livros if livro.disponivel)
        emprestados = len(self.livros) - disponiveis
        
        print("\n" + "="*40)
        print("ESTATÍSTICAS DA BIBLIOTECA")
        print("="*40)
        print(f"Total de livros: {len(self.livros)}")
        print(f"Livros disponíveis: {disponiveis}")
        print(f"Livros emprestados: {emprestados}")
        return disponiveis, emprestados
    
    def buscar_livro(self, termo_busca, por_autor=False):
        """Desafio 3: Busca livros por título ou por autor"""
        resultados = []
        termo_busca = termo_busca.lower()
        
        for livro in self.livros:
            if por_autor:
                if termo_busca in livro.autor.lower():
                    resultados.append(livro)
            else:
                if termo_busca in livro.titulo.lower():
                    resultados.append(livro)
        
        return resultados
    
    def emprestar_livro(self, titulo):
        """Método auxiliar para empréstimo com busca"""
        livros_encontrados = self.buscar_livro(titulo)
        
        if not livros_encontrados:
            return f"Erro: Livro '{titulo}' não encontrado."
        
        if len(livros_encontrados) > 1:
            return "Erro: Múltiplos livros encontrados. Seja mais específico."
        
        livro = livros_encontrados[0]
        return livro.emprestar()
    
    def devolver_livro(self, titulo):
        """Método auxiliar para devolução com busca"""
        livros_encontrados = self.buscar_livro(titulo)
        
        if not livros_encontrados:
            return f"Erro: Livro '{titulo}' não encontrado."
        
        if len(livros_encontrados) > 1:
            return "Erro: Múltiplos livros encontrados. Seja mais específico."
        
        livro = livros_encontrados[0]
        return livro.devolver()

# Desafio 5: Menu interativo
def menu_interativo():
    biblioteca = Biblioteca()
    
    # Adicionando alguns livros iniciais
    biblioteca.adicionar_livro(Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954))
    biblioteca.adicionar_livro(Livro("1984", "George Orwell", 1949))
    biblioteca.adicionar_livro(Livro("Dom Casmurro", "Machado de Assis", 1899))
    biblioteca.adicionar_livro(Livro("Memórias Póstumas de Brás Cubas", "Machado de Assis", 1881))
    biblioteca.adicionar_livro(Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943))
    
    while True:
        print("\n" + "="*60)
        print("SISTEMA DE BIBLIOTECA - MENU PRINCIPAL")
        print("="*60)
        print("1 - Listar todos os livros")
        print("2 - Listar livros disponíveis")
        print("3 - Adicionar livro")
        print("4 - Emprestar livro")
        print("5 - Devolver livro")
        print("6 - Remover livro")
        print("7 - Buscar livro por título")
        print("8 - Buscar livro por autor")
        print("9 - Estatísticas da biblioteca")
        print("0 - Sair")
        print("="*60)
        
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            biblioteca.listar_livros()
        
        elif opcao == "2":
            biblioteca.listar_livros_disponiveis()
        
        elif opcao == "3":
            print("\n--- ADICIONAR NOVO LIVRO ---")
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            try:
                ano = int(input("Ano de publicação: ").strip())
                novo_livro = Livro(titulo, autor, ano)
                print(biblioteca.adicionar_livro(novo_livro))
            except ValueError:
                print("Erro: Ano deve ser um número inteiro.")
        
        elif opcao == "4":
            print("\n--- EMPRESTAR LIVRO ---")
            titulo = input("Título do livro a emprestar: ").strip()
            resultado = biblioteca.emprestar_livro(titulo)
            print(resultado)
        
        elif opcao == "5":
            print("\n--- DEVOLVER LIVRO ---")
            titulo = input("Título do livro a devolver: ").strip()
            resultado = biblioteca.devolver_livro(titulo)
            print(resultado)
        
        elif opcao == "6":
            print("\n--- REMOVER LIVRO ---")
            titulo = input("Título do livro a remover: ").strip()
            resultado = biblioteca.remover_livro(titulo)
            print(resultado)
        
        elif opcao == "7":
            print("\n--- BUSCAR LIVRO POR TÍTULO ---")
            titulo = input("Digite o título (ou parte dele): ").strip()
            resultados = biblioteca.buscar_livro(titulo)
            
            if resultados:
                print(f"\nEncontrados {len(resultados)} livro(s):")
                for i, livro in enumerate(resultados, 1):
                    print(f"{i}. {livro}")
            else:
                print("Nenhum livro encontrado.")
        
        elif opcao == "8":
            print("\n--- BUSCAR LIVRO POR AUTOR ---")
            autor = input("Digite o nome do autor (ou parte dele): ").strip()
            resultados = biblioteca.buscar_livro(autor, por_autor=True)
            
            if resultados:
                print(f"\nEncontrados {len(resultados)} livro(s) do autor:")
                for i, livro in enumerate(resultados, 1):
                    print(f"{i}. {livro}")
            else:
                print("Nenhum livro encontrado para este autor.")
        
        elif opcao == "9":
            biblioteca.contar_livros()
        
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        
        else:
            print("Opção inválida! Tente novamente.")
        
        input("\nPressione Enter para continuar...")

# Executando o sistema
if __name__ == "__main__":
    # Demonstração das funcionalidades básicas
    print("=== DEMONSTRAÇÃO DO SISTEMA DE BIBLIOTECA ===")
    
    # Criando a biblioteca e livros
    biblioteca = Biblioteca()
    
    livro1 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", 1954)
    livro2 = Livro("1984", "George Orwell", 1949)
    livro3 = Livro("Dom Casmurro", "Machado de Assis", 1899)
    livro4 = Livro("Memórias Póstumas de Brás Cubas", "Machado de Assis", 1881)
    livro5 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943)
    
    # Adicionando livros
    biblioteca.adicionar_livro(livro1)
    biblioteca.adicionar_livro(livro2)
    biblioteca.adicionar_livro(livro3)
    biblioteca.adicionar_livro(livro4)
    biblioteca.adicionar_livro(livro5)
    
    # Desafio 1: Contar livros
    print("\n1. CONTAGEM DE LIVROS:")
    biblioteca.contar_livros()
    
    # Emprestando um livro
    print("\n2. EMPRÉSTIMO:")
    print(livro1.emprestar())
    
    # Tentativa de empréstimo duplicado (Desafio 4)
    print("\n3. TENTATIVA DE EMPRÉSTIMO DUPLICADO:")
    print(livro1.emprestar())
    
    # Contagem atualizada
    print("\n4. CONTAGEM APÓS EMPRÉSTIMO:")
    biblioteca.contar_livros()
    
    # Desafio 3: Busca por autor
    print("\n5. BUSCA POR AUTOR 'Machado de Assis':")
    livros_machado = biblioteca.buscar_livro("Machado de Assis", por_autor=True)
    for livro in livros_machado:
        print(f" - {livro}")
    
    # Desafio 2: Remover livro
    print("\n6. REMOÇÃO DE LIVRO:")
    print(biblioteca.remover_livro("1984"))
    
    # Listagem final
    print("\n7. LISTAGEM FINAL:")
    biblioteca.listar_livros()
    
    # Iniciando menu interativo
    print("\n" + "="*60)
    print("INICIANDO MENU INTERATIVO...")
    print("="*60)
    menu_interativo()