"""
Além da Meta Concursos - Templates de Carreiras Policiais e Segurança Pública.
Todas as disciplinas são cadastradas de forma 100% individualizada para permitir
organização precisa de horas, peso no edital, ciclo tático, revisões e caderno de erros.
"""

CAREER_TEMPLATES = {
    "PM": {
        "label": "Polícia Militar (PM)",
        "default_role": "Polícia Militar - Soldado PM",
        "countdown_title": "Operação Polícia Militar - Dia D",
        "subjects": [
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 55.0,
                "weight": 3.0,
                "topics": [
                    "Interpretação e Compreensão de Textos",
                    "Ortografia Oficial e Acentuação Gráfica",
                    "Classes de Palavras (Verbos, Pronomes e Conjunções)",
                    "Sintaxe da Oração e do Período",
                    "Concordância Verbal e Nominal",
                    "Regência Verbal, Nominal e Crase",
                    "Pontuação e Reescrita de Frases"
                ]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Proposições Lógicas, Conectivos e Tabelas-Verdade",
                    "Equivalências e Negações Lógicas (Leis de De Morgan)",
                    "Diagramas Lógicos e Lógica de Argumentação",
                    "Análise Combinatória e Noções de Probabilidade"
                ]
            },
            {
                "name": "Matemática",
                "category": "Básica",
                "color": "#f59e0b",
                "icon": "fa-square-root-variable",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Conjuntos Numéricos e Problemas Aritméticos",
                    "Razão, Proporção, Regra de Três Simples e Composta",
                    "Porcentagem e Juros Simples",
                    "Equações de 1º e 2º Grau e Sistemas Lineares",
                    "Geometria Plana e Espacial Básica"
                ]
            },
            {
                "name": "Informática",
                "category": "Básica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 30.0,
                "weight": 1.5,
                "topics": [
                    "Sistema Operacional Windows e Gerenciamento de Arquivos",
                    "Editores de Texto e Planilhas (Pacote Office / LibreOffice)",
                    "Redes de Computadores, Internet, Intranet e Navegadores",
                    "Segurança da Informação, Vírus, Golpes Digitais e Backup"
                ]
            },
            {
                "name": "Atualidades e Conhecimentos Regionais",
                "category": "Básica",
                "color": "#14b8a6",
                "icon": "fa-earth-americas",
                "target_hours": 25.0,
                "weight": 1.5,
                "topics": [
                    "História e Formação Política do Estado",
                    "Geografia Física, Humana e Econômica Regional",
                    "Atualidades Nacionais e Segurança Pública"
                ]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": [
                    "Princípios Fundamentais da CF/88 (Arts. 1º a 4º)",
                    "Direitos e Garantias Fundamentais (Art. 5º)",
                    "Remédios Constitucionais (HC, MS, HD, MI, Ação Popular)",
                    "Militares dos Estados e do DF (Art. 42 da CF/88)",
                    "Segurança Pública (Art. 144 - PM, CBM, PC, PF, PRF e PP)"
                ]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Princípios da Administração Pública (LIMPE e Implícitos)",
                    "Poderes Administrativos e Poder de Polícia",
                    "Atos Administrativos (Requisitos, Atributos e Extinção)",
                    "Agentes Públicos e Responsabilidade Civil do Estado"
                ]
            },
            {
                "name": "Direito Penal",
                "category": "Jurídica",
                "color": "#ef4444",
                "icon": "fa-handcuffs",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": [
                    "Aplicação da Lei Penal e Teoria do Crime",
                    "Excludentes de Ilicitude (Legítima Defesa e Estrito Cumprimento)",
                    "Crimes contra a Pessoa e contra o Patrimônio",
                    "Crimes contra a Administração Pública"
                ]
            },
            {
                "name": "Direito Penal Militar",
                "category": "Jurídica",
                "color": "#dc2626",
                "icon": "fa-shield-halved",
                "target_hours": 40.0,
                "weight": 2.5,
                "topics": [
                    "Aplicação da Lei Penal Militar e Crime Militar em Tempo de Paz (Art. 9º CPM)",
                    "Imputabilidade, Concurso de Agentes e Penas Principais/Acessórias no CPM",
                    "Crimes Militares contra a Autoridade ou Disciplina Militar (Motim, Revolta, Insubordinação)",
                    "Crimes contra o Serviço Militar e o Dever Militar (Deserção, Abandono de Posto)",
                    "Crimes contra a Administração Militar"
                ]
            },
            {
                "name": "Direito Processual Penal",
                "category": "Jurídica",
                "color": "#f97316",
                "icon": "fa-scale-balanced",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Inquérito Policial e Termo Circunstanciado",
                    "Prisão em Flagrante, Preventiva e Temporária",
                    "Provas, Cadeia de Custódia e Busca e Apreensão"
                ]
            },
            {
                "name": "Direito Processual Penal Militar",
                "category": "Jurídica",
                "color": "#ea580c",
                "icon": "fa-gavel",
                "target_hours": 30.0,
                "weight": 2.0,
                "topics": [
                    "Polícia Judiciária Militar e Inquérito Policial Militar (IPM)",
                    "Prisão em Flagrante, Preventiva e Menagem no CPPM",
                    "Competência da Justiça Militar Estadual e Conselhos de Justiça"
                ]
            },
            {
                "name": "Legislação Penal Especial",
                "category": "Específica",
                "color": "#8b5cf6",
                "icon": "fa-gun",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Lei de Drogas (Lei 11.343/06)",
                    "Estatuto do Desarmamento (Lei 10.826/03)",
                    "Nova Lei de Abuso de Autoridade (Lei 13.869/19)",
                    "Lei Maria da Penha (Lei 11.340/06)",
                    "Lei de Tortura (Lei 9.455/97) e Crimes Hediondos (Lei 8.072/90)"
                ]
            },
            {
                "name": "Direitos Humanos",
                "category": "Específica",
                "color": "#ec4899",
                "icon": "fa-hand-holding-heart",
                "target_hours": 30.0,
                "weight": 1.5,
                "topics": [
                    "Teoria Geral e Declaração Universal dos Direitos Humanos (DUDH)",
                    "Pacto de San José da Costa Rica (Convenção Americana)",
                    "Diretrizes Nacionais sobre Uso Progressivo e Diferenciado da Força"
                ]
            },
            {
                "name": "Estatuto e Legislação PM",
                "category": "Específica",
                "color": "#d97706",
                "icon": "fa-id-badge",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Lei Orgânica Nacional das Polícias Militares (Lei 14.751/2023)",
                    "Estatuto dos Policiais Militares do Estado (Ingresso, Hierarquia e Deveres)",
                    "Código de Ética e Regulamento Disciplinar da PM"
                ]
            }
        ]
    },
    "PRF": {
        "label": "Polícia Rodoviária Federal (PRF)",
        "default_role": "Polícia Rodoviária Federal - PRF",
        "countdown_title": "Operação PRF - Dia D",
        "subjects": [
            {
                "name": "Legislação de Trânsito (CTB)",
                "category": "Específica",
                "color": "#f43f5e",
                "icon": "fa-car-burst",
                "target_hours": 80.0,
                "weight": 3.5,
                "topics": [
                    "Sistema Nacional de Trânsito (Órgãos e Competências)",
                    "Normas Gerais de Circulação e Conduta (Arts. 26 a 67 CTB)",
                    "Habilitação, Registro e Licenciamento de Veículos",
                    "Infrações, Penalidades e Medidas Administrativas",
                    "Crimes de Trânsito (Arts. 291 a 312 CTB)",
                    "Resoluções do CONTRAN (Pesos, Dimensões, Equipamentos, Etilômetro)"
                ]
            },
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Compreensão e Interpretação de Textos (Padrão Cebraspe)",
                    "Morfossintaxe, Reescrita e Coesão Textual",
                    "Concordância, Regência, Crase e Pontuação",
                    "Redação Oficial (Manual da Presidência)"
                ]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Lógica Proposicional, Conectivos e Argumentação",
                    "Análise Combinatória e Probabilidade",
                    "Funções, Porcentagem, Taxas de Variação e Geometria Básica"
                ]
            },
            {
                "name": "Informática",
                "category": "Básica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Redes de Computadores, Internet e Computação em Nuvem",
                    "Segurança da Informação, Malwares, Criptografia e ataques",
                    "Sistemas Operacionais (Windows e Linux) e Conceitos de Dados"
                ]
            },
            {
                "name": "Física",
                "category": "Específica",
                "color": "#0ea5e9",
                "icon": "fa-atom",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Cinemática Escalar e Vetorial (MRU e MRUV)",
                    "Leis de Newton, Atrito e Dinâmica em Curvas",
                    "Trabalho, Energia Cinética e Conservação de Energia",
                    "Impulso, Quantidade de Movimento e Colisões"
                ]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Princípios Fundamentais e Direitos e Garantias Fundamentais (Art. 5º)",
                    "Direitos Sociais, Nacionalidade e Direitos Políticos",
                    "Poder Executivo e Defesa do Estado",
                    "Segurança Pública (Art. 144 e § 2º - Competências da PRF)"
                ]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Organização Administrativa e Princípios",
                    "Poderes Administrativos e Poder de Polícia",
                    "Atos Administrativos, Responsabilidade Civil e Improbidade",
                    "Agentes Públicos e Regime Jurídico Único (Lei 8.112/90)"
                ]
            },
            {
                "name": "Direito Penal",
                "category": "Jurídica",
                "color": "#ef4444",
                "icon": "fa-handcuffs",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Aplicação da Lei Penal, Teoria do Crime e Ilicitude",
                    "Crimes contra a Pessoa e contra o Patrimônio",
                    "Crimes contra a Dignidade Sexual, Fé Pública e Administração Pública",
                    "Contrabando e Descaminho"
                ]
            },
            {
                "name": "Direito Processual Penal",
                "category": "Jurídica",
                "color": "#f97316",
                "icon": "fa-scale-balanced",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Ação Penal e Inquérito Policial / Termo Circunstanciado",
                    "Provas, Cadeia de Custódia e Diligências Investigatórias",
                    "Prisões em Flagrante, Preventiva e Temporária"
                ]
            },
            {
                "name": "Legislação Penal Especial",
                "category": "Jurídica",
                "color": "#8b5cf6",
                "icon": "fa-gun",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Lei de Drogas (11.343/06) e Estatuto do Desarmamento (10.826/03)",
                    "Abuso de Autoridade (13.869/19) e Lei de Tortura (9.455/97)",
                    "Crimes Ambientais (9.605/98), Crimes Hediondos e Juizados Especiais (9.099/95)"
                ]
            },
            {
                "name": "Direitos Humanos",
                "category": "Específica",
                "color": "#ec4899",
                "icon": "fa-hand-holding-heart",
                "target_hours": 25.0,
                "weight": 1.5,
                "topics": [
                    "Teoria Geral dos Direitos Humanos e Direitos Humanos na CF/88",
                    "Declaração Universal dos Direitos Humanos e Pacto de San José da Costa Rica"
                ]
            },
            {
                "name": "Ética e Geopolítica",
                "category": "Básica",
                "color": "#14b8a6",
                "icon": "fa-compass",
                "target_hours": 25.0,
                "weight": 1.5,
                "topics": [
                    "Ética no Serviço Público e Código de Ética (Decreto 1.171/94)",
                    "Geopolítica Brasileira, Matriz de Transportes, Fronteiras e Meio Ambiente"
                ]
            }
        ]
    },
    "PF": {
        "label": "Polícia Federal (PF - Agente / Escrivão)",
        "default_role": "Polícia Federal - Agente",
        "countdown_title": "Operação Polícia Federal - Dia D",
        "subjects": [
            {
                "name": "Informática",
                "category": "Específica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 85.0,
                "weight": 3.5,
                "topics": [
                    "Redes de Comunicação, Modelo OSI, TCP/IP, Protocolos e Segurança",
                    "Segurança da Informação, Criptografia, Certificação e Malwares",
                    "Bancos de Dados Relacionais, Modelagem ER e Linguagem SQL",
                    "Programação Python e R aplicada à Ciência de Dados",
                    "Teoria da Informação, Big Data, Mineração de Dados e Aprendizado de Máquina",
                    "Computação em Nuvem e Sistemas Operacionais"
                ]
            },
            {
                "name": "Contabilidade Geral",
                "category": "Específica",
                "color": "#14b8a6",
                "icon": "fa-calculator",
                "target_hours": 65.0,
                "weight": 3.0,
                "topics": [
                    "Conceito, Objeto, Patrimônio e Equação Fundamental",
                    "Fatos Contábeis, Método das Partidas Dobradas e Lançamentos",
                    "Contas Patrimoniais e de Resultado (Plano de Contas)",
                    "Balanço Patrimonial (Ativo, Passivo e PL)",
                    "Demonstração do Resultado do Exercício (DRE)",
                    "Operações com Mercadorias, Depreciação e Provisões"
                ]
            },
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 55.0,
                "weight": 3.0,
                "topics": [
                    "Compreensão e Interpretação de Textos (Padrão Cebraspe)",
                    "Tipologia Textual, Coesão e Coerência",
                    "Morfossintaxe, Concordância, Regência e Crase",
                    "Reescrita de Frases e Redação Oficial"
                ]
            },
            {
                "name": "Estatística",
                "category": "Básica",
                "color": "#0ea5e9",
                "icon": "fa-chart-line",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": [
                    "Estatística Descritiva (Média, Mediana, Moda, Variância e Desvio Padrão)",
                    "Probabilidade Condicional, Teorema de Bayes e Variáveis Aleatórias",
                    "Distribuições de Probabilidade (Binomial, Poisson e Normal)",
                    "Amostragem, Estimação, Testes de Hipóteses e Regressão Linear"
                ]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Lógica Proposicional, Tabelas-Verdade, Equivalências e Negações",
                    "Lógica de Argumentação e Lógica de Primeira Ordem",
                    "Conjuntos e Princípios de Contagem (Análise Combinatória)"
                ]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Direitos e Garantias Fundamentais (Art. 5º ao 17)",
                    "Organização Político-Administrativa e Poder Executivo",
                    "Defesa do Estado e Segurança Pública (Art. 144, § 1º - Competências da PF)"
                ]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Organização Administrativa, Poderes da Administração e Poder de Polícia",
                    "Atos Administrativos, Controle e Responsabilidade Civil do Estado",
                    "Agentes Públicos (Lei 8.112/90), Improbidade e Licitações"
                ]
            },
            {
                "name": "Direito Penal",
                "category": "Jurídica",
                "color": "#ef4444",
                "icon": "fa-handcuffs",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Aplicação da Lei Penal, Teoria do Crime e Concurso de Pessoas",
                    "Crimes contra a Pessoa, Patrimônio e Fé Pública",
                    "Crimes contra a Administração Pública, Contrabando e Descaminho"
                ]
            },
            {
                "name": "Direito Processual Penal",
                "category": "Jurídica",
                "color": "#f97316",
                "icon": "fa-scale-balanced",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Inquérito Policial Federal (Instauração, Prazos e Diligências)",
                    "Provas, Exame de Corpo de Delito, Busca e Apreensão e Cadeia de Custódia",
                    "Prisão em Flagrante, Preventiva e Temporária"
                ]
            },
            {
                "name": "Legislação Penal Especial",
                "category": "Jurídica",
                "color": "#8b5cf6",
                "icon": "fa-gun",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Lei de Drogas (11.343/06), Estatuto do Desarmamento e Abuso de Autoridade",
                    "Organizações Criminosas (Lei 12.850/13) e Interceptação Telefônica (Lei 9.296/96)",
                    "Lavagem de Capitais (Lei 9.613/98), Crimes Ambientais e Estatuto do Estrangeiro/Migração"
                ]
            }
        ]
    },
    "PC": {
        "label": "Polícia Civil (Agente / Investigador / Escrivão)",
        "default_role": "Polícia Civil - Agente / Investigador",
        "countdown_title": "Operação Polícia Civil - Dia D",
        "subjects": [
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 50.0,
                "weight": 3.0,
                "topics": [
                    "Interpretação e Compreensão de Textos",
                    "Ortografia, Acentuação e Classes de Palavras",
                    "Sintaxe, Concordância, Regência e Crase",
                    "Pontuação e Redação Oficial"
                ]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Lógica Proposicional: Proposições Simples e Compostas, Conectivos",
                    "Tabelas-Verdade, Equivalências e Negações Lógicas (De Morgan)",
                    "Diagramas Lógicos, Conjuntos e Argumentação",
                    "Análise Combinatória e Probabilidade"
                ]
            },
            {
                "name": "Informática",
                "category": "Específica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Sistemas Operacionais (Windows e Linux)",
                    "Redes TCP/IP, Endereçamento, DNS, DHCP e Navegação",
                    "Segurança da Informação, Criptografia, Malwares e Backup",
                    "Computação em Nuvem e Rastreabilidade de Crimes Eletrônicos",
                    "Editores de Texto e Planilhas Eletrônicas"
                ]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": [
                    "Princípios Fundamentais da CF/88",
                    "Direitos e Garantias Fundamentais (Art. 5º)",
                    "Remédios Constitucionais (HC, MS, HD, MI e Ação Popular)",
                    "Segurança Pública na Constituição (Art. 144)",
                    "Organização do Estado e Poder Executivo"
                ]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": [
                    "Princípios da Administração Pública (LIMPE e Proporcionalidade)",
                    "Poderes Administrativos e Poder de Polícia",
                    "Atos Administrativos (Requisitos, Atributos e Extinção)",
                    "Agentes Públicos e Responsabilidade Civil do Estado",
                    "Improbidade Administrativa (Lei 8.429/92) e Licitações (Lei 14.133/21)"
                ]
            },
            {
                "name": "Direito Penal",
                "category": "Jurídica",
                "color": "#ef4444",
                "icon": "fa-handcuffs",
                "target_hours": 60.0,
                "weight": 3.0,
                "topics": [
                    "Aplicação da Lei Penal e Teoria do Crime",
                    "Ilicitude, Culpabilidade e Concurso de Pessoas",
                    "Crimes contra a Pessoa e contra o Patrimônio",
                    "Crimes contra a Dignidade Sexual e Administração Pública"
                ]
            },
            {
                "name": "Direito Processual Penal",
                "category": "Jurídica",
                "color": "#f97316",
                "icon": "fa-scale-balanced",
                "target_hours": 60.0,
                "weight": 3.0,
                "topics": [
                    "Inquérito Policial (Instauração, Prazos e Diligências)",
                    "Ação Penal, Provas e Cadeia de Custódia",
                    "Prisão em Flagrante, Preventiva, Temporária e Audiência de Custódia",
                    "Medidas Cautelares Diversas da Prisão e Juiz das Garantias"
                ]
            },
            {
                "name": "Legislação Penal Especial",
                "category": "Jurídica",
                "color": "#8b5cf6",
                "icon": "fa-gun",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Lei de Drogas (11.343/06) e Estatuto do Desarmamento (10.826/03)",
                    "Abuso de Autoridade (13.869/19) e Organizações Criminosas (12.850/13)",
                    "Crimes Hediondos (8.072/90), Tortura (9.455/97) e Lei Maria da Penha (11.340/06)",
                    "Interceptação Telefônica e Telemática (Lei 9.296/96)"
                ]
            },
            {
                "name": "Direitos Humanos",
                "category": "Específica",
                "color": "#ec4899",
                "icon": "fa-hand-holding-heart",
                "target_hours": 35.0,
                "weight": 1.5,
                "topics": [
                    "Conceito, Evolução Histórica e Características dos Direitos Humanos",
                    "Declaração Universal dos Direitos Humanos (DUDH)",
                    "Pacto de San José da Costa Rica (Convenção Americana)",
                    "Direitos Humanos na CF/88 e Uso Diferenciado da Força"
                ]
            },
            {
                "name": "Medicina Legal",
                "category": "Específica",
                "color": "#14b8a6",
                "icon": "fa-microscope",
                "target_hours": 35.0,
                "weight": 1.5,
                "topics": [
                    "Introdução à Medicina Legal e Documentos Médico-Legais",
                    "Traumatologia Forense (Instrumentos e Lesões)",
                    "Tanatologia Forense (Sinais de Morte e Cronotanatognose)",
                    "Asfixiologia Forense"
                ]
            },
            {
                "name": "Criminalística",
                "category": "Específica",
                "color": "#0ea5e9",
                "icon": "fa-fingerprint",
                "target_hours": 30.0,
                "weight": 1.5,
                "topics": [
                    "Criminalística de Campo: Local de Crime (Isolamento e Preservação)",
                    "Vestígios, Evidências, Indícios e Cadeia de Custódia Material",
                    "Balística Forense e Identificação Papiloscópica"
                ]
            },
            {
                "name": "Estatuto da Polícia Civil",
                "category": "Específica",
                "color": "#f59e0b",
                "icon": "fa-id-badge",
                "target_hours": 35.0,
                "weight": 1.5,
                "topics": [
                    "Lei Orgânica Nacional das Polícias Civis (Lei 14.735/2023)",
                    "Estatuto da Polícia Civil Estadual (Provimento, Deveres e Regime Disciplinar)",
                    "Estrutura Orgânica da Segurança Pública Estadual"
                ]
            }
        ]
    },
    "PP": {
        "label": "Polícia Penal (Estadual / SENAPPEN)",
        "default_role": "Polícia Penal - Policial Penal",
        "countdown_title": "Operação Polícia Penal - Dia D",
        "subjects": [
            {
                "name": "Lei de Execução Penal (LEP)",
                "category": "Específica",
                "color": "#f59e0b",
                "icon": "fa-lock",
                "target_hours": 70.0,
                "weight": 3.5,
                "topics": [
                    "Objeto, Classificação dos Condenados e Assistência ao Preso",
                    "Trabalho Interno/Externo, Deveres, Direitos e Faltas Disciplinares",
                    "Regimes de Cumprimento, Progressão, Remição e Livramento Condicional",
                    "Órgãos da Execução Penal e Estabelecimentos Penais",
                    "Regime Disciplinar Diferenciado (RDD) e Sistema Penitenciário"
                ]
            },
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 50.0,
                "weight": 3.0,
                "topics": [
                    "Interpretação de Textos e Tipologia Textual",
                    "Sintaxe, Concordância, Regência, Crase e Pontuação",
                    "Redação Oficial"
                ]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 35.0,
                "weight": 1.5,
                "topics": [
                    "Lógica Proposicional, Conectivos e Tabelas-Verdade",
                    "Equivalências, Negações e Conjuntos",
                    "Porcentagem, Razão, Proporção e Probabilidade"
                ]
            },
            {
                "name": "Informática",
                "category": "Básica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 30.0,
                "weight": 1.5,
                "topics": [
                    "Sistema Operacional Windows e Pacote Office / LibreOffice",
                    "Redes de Computadores, Navegadores e Correio Eletrônico",
                    "Segurança da Informação, Malwares e Backup"
                ]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Princípios Fundamentais e Direitos e Garantias Individuais (Art. 5º - Direitos do Preso)",
                    "Remédios Constitucionais",
                    "Segurança Pública e Polícia Penal na CF/88 (Art. 144, VI e § 5º-A)"
                ]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Princípios da Administração Pública",
                    "Poderes Administrativos e Poder de Polícia",
                    "Atos Administrativos, Agentes Públicos e Regime Disciplinar",
                    "Responsabilidade Civil do Estado e Improbidade Administrativa"
                ]
            },
            {
                "name": "Direito Penal",
                "category": "Jurídica",
                "color": "#ef4444",
                "icon": "fa-handcuffs",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": [
                    "Teoria do Crime, Ilicitude, Culpabilidade e Penas",
                    "Crimes contra a Pessoa e contra o Patrimônio",
                    "Crimes contra a Administração Pública (Facilitação de Fuga, Prevaricação Imprópria, Motim de Presos)"
                ]
            },
            {
                "name": "Direito Processual Penal",
                "category": "Jurídica",
                "color": "#f97316",
                "icon": "fa-scale-balanced",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Inquérito Policial e Ação Penal",
                    "Provas, Busca Pessoal/Domiciliar e Cadeia de Custódia",
                    "Prisões em Flagrante, Preventiva, Temporária e Audiência de Custódia"
                ]
            },
            {
                "name": "Legislação Penal Especial",
                "category": "Jurídica",
                "color": "#8b5cf6",
                "icon": "fa-gun",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Lei de Drogas (11.343/06) e Estatuto do Desarmamento (10.826/03)",
                    "Abuso de Autoridade (13.869/19) e Lei de Tortura (9.455/97)",
                    "Crimes Hediondos (8.072/90) e Organizações Criminosas (12.850/13)"
                ]
            },
            {
                "name": "Direitos Humanos",
                "category": "Específica",
                "color": "#ec4899",
                "icon": "fa-hand-holding-heart",
                "target_hours": 40.0,
                "weight": 2.5,
                "topics": [
                    "Teoria Geral e Declaração Universal dos Direitos Humanos (DUDH)",
                    "Regras Mínimas da ONU para Tratamento de Presos (Regras de Mandela e Regras de Bangkok)",
                    "Prevenção e Combate à Tortura e Tratamento Degradante"
                ]
            }
        ]
    },
    "PERITO": {
        "label": "Perito Criminal (Polícia Científica / PF)",
        "default_role": "Perito Criminal - Polícia Científica",
        "countdown_title": "Operação Perito Criminal - Dia D",
        "subjects": [
            {
                "name": "Criminalística",
                "category": "Específica",
                "color": "#0ea5e9",
                "icon": "fa-fingerprint",
                "target_hours": 70.0,
                "weight": 3.5,
                "topics": [
                    "Conceito, Histórico, Princípios da Criminalística (Locard, Observação, Descrição)",
                    "Local de Crime: Classificação, Isolamento, Preservação e Levantamento Pericial",
                    "Vestígios, Evidências, Indícios e Cadeia de Custódia (Arts. 158-A a 158-F do CPP)",
                    "Balística Forense: Armas, Munições, Resíduos de Disparo e Exames de Confronto",
                    "Documentoscopia, Grafoscopia e Papiloscopia Forense",
                    "Perícia em Locais de Acidente de Trânsito e Crimes contra o Patrimônio"
                ]
            },
            {
                "name": "Medicina Legal",
                "category": "Específica",
                "color": "#14b8a6",
                "icon": "fa-microscope",
                "target_hours": 60.0,
                "weight": 3.0,
                "topics": [
                    "Perícias e Documentos Médico-Legais (Laudo, Parecer, Atestado e Auto)",
                    "Traumatologia Forense: Energias Mecânicas, Físicas, Químicas e Instrumentos",
                    "Tanatologia Forense: Sinais de Morte, Fenômenos Cadavéricos e Cronotanatognose",
                    "Asfixiologia Forense (Enforcamento, Estrangulamento, Esganadura, Afogamento)",
                    "Sexologia Forense e Antropologia Médico-Legal (Identificação Humana)"
                ]
            },
            {
                "name": "Biologia Forense e Genética",
                "category": "Específica",
                "color": "#22c55e",
                "icon": "fa-dna",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Biologia Celular, Molecular e Estrutura dos Ácidos Nucleicos (DNA/RNA)",
                    "Genética Forense: Extração de DNA, PCR, Marcadores STR e Banco de Perfis Genéticos",
                    "Análise de Manchas Biológicas (Sangue, Sêmen, Saliva e Pelos)",
                    "Entomologia Forense (Estimativa do Intervalo Pós-Morte) e Botânica Forense"
                ]
            },
            {
                "name": "Química Forense e Toxicologia",
                "category": "Específica",
                "color": "#a855f7",
                "icon": "fa-flask-vial",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Química Analítica e Instrumental (Cromatografia GC/HPLC e Espectrofotometria)",
                    "Toxicologia Forense: Álcool, Drogas de Abuso, Venenos e Metais Pesados",
                    "Análise Química de Resíduos de Disparo de Arma de Fogo (GSR) e Explosivos",
                    "Identificação de Substâncias Entorpecentes e Testes Presuntivos/Definitivos"
                ]
            },
            {
                "name": "Física Forense",
                "category": "Específica",
                "color": "#f43f5e",
                "icon": "fa-atom",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Cinemática, Dinâmica, Conservação de Energia e Quantidade de Movimento",
                    "Física Aplicada a Acidentes de Trânsito (Frenagem, Colisões e Velocidade)",
                    "Balística Física (Trajetória, Energia Cinética e Poder de Parada)",
                    "Óptica, Acústica Forense e Termodinâmica Aplicada a Incêndios"
                ]
            },
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Compreensão e Interpretação de Textos",
                    "Morfossintaxe, Concordância, Regência e Crase",
                    "Pontuação, Coesão, Coerência e Reescrita de Frases",
                    "Redação Oficial e Técnica"
                ]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Lógica Proposicional, Conectivos, Tabelas-Verdade e Equivalências",
                    "Diagramas Lógicos, Conjuntos e Lógica de Argumentação",
                    "Análise Combinatória, Probabilidade e Noções de Estatística"
                ]
            },
            {
                "name": "Informática",
                "category": "Básica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Sistemas Operacionais (Windows e Linux) e Sistemas de Arquivos",
                    "Redes de Computadores, Protocolos TCP/IP, Internet e Navegadores",
                    "Segurança da Informação, Criptografia, Malwares e Computação em Nuvem",
                    "Noções de Computação Forense e Preservação de Vestígios Digitais"
                ]
            },
            {
                "name": "Direito Penal",
                "category": "Jurídica",
                "color": "#ef4444",
                "icon": "fa-handcuffs",
                "target_hours": 40.0,
                "weight": 2.0,
                "topics": [
                    "Aplicação da Lei Penal e Teoria Geral do Crime",
                    "Ilicitude, Culpabilidade e Concurso de Pessoas",
                    "Crimes contra a Pessoa (Homicídio, Lesões Corporais) e contra o Patrimônio",
                    "Crimes contra a Administração Pública e Falsidade Documental"
                ]
            },
            {
                "name": "Direito Processual Penal",
                "category": "Jurídica",
                "color": "#f97316",
                "icon": "fa-scale-balanced",
                "target_hours": 50.0,
                "weight": 2.5,
                "topics": [
                    "Inquérito Policial e Meios de Prova no Processo Penal",
                    "Exame de Corpo de Delito e Perícias em Geral (Arts. 158 a 184 do CPP)",
                    "Cadeia de Custódia da Prova Material (Arts. 158-A a 158-F do CPP)",
                    "Busca e Apreensão e Quebra de Sigilo de Dados"
                ]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Princípios Fundamentais da CF/88",
                    "Direitos e Garantias Fundamentais (Art. 5º - Inviolabilidade e Provas Ilícitas)",
                    "Segurança Pública na Constituição (Art. 144)"
                ]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 30.0,
                "weight": 1.5,
                "topics": [
                    "Princípios da Administração Pública (LIMPE)",
                    "Poderes Administrativos e Atos Administrativos",
                    "Agentes Públicos, Responsabilidade Civil do Estado e Improbidade Administrativa"
                ]
            },
            {
                "name": "Legislação Penal Especial",
                "category": "Jurídica",
                "color": "#8b5cf6",
                "icon": "fa-gun",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Lei de Drogas (Lei 11.343/06) e Laudo de Constatação",
                    "Estatuto do Desarmamento (Lei 10.826/03)",
                    "Crimes Ambientais (Lei 9.605/98) e Abuso de Autoridade (Lei 13.869/19)"
                ]
            },
            {
                "name": "Legislação da Perícia Criminal",
                "category": "Específica",
                "color": "#d97706",
                "icon": "fa-id-badge",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": [
                    "Lei 12.030/2009 (Perícias Oficiais de Natureza Criminal e Autonomia Técnica)",
                    "Identificação Criminal (Lei 12.037/2009) e Perfil Genético",
                    "Estrutura da Polícia Científica / Instituto de Criminalística e Estatuto Estadual"
                ]
            }
        ]
    },
    "CUSTOM": {
        "label": "Personalizada / Outro Concurso",
        "default_role": "Concurso Público - Alvo Personalizado",
        "countdown_title": "Operação Aprovação - Dia D",
        "subjects": [
            {
                "name": "Língua Portuguesa",
                "category": "Básica",
                "color": "#10b981",
                "icon": "fa-book-bookmark",
                "target_hours": 50.0,
                "weight": 3.0,
                "topics": ["Interpretação de Textos", "Gramática Essencial"]
            },
            {
                "name": "Raciocínio Lógico",
                "category": "Básica",
                "color": "#eab308",
                "icon": "fa-brain",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": ["Estruturas Lógicas e Equivalências"]
            },
            {
                "name": "Informática",
                "category": "Básica",
                "color": "#6366f1",
                "icon": "fa-network-wired",
                "target_hours": 35.0,
                "weight": 2.0,
                "topics": ["Sistemas Operacionais, Redes e Segurança da Informação"]
            },
            {
                "name": "Direito Constitucional",
                "category": "Jurídica",
                "color": "#3b82f6",
                "icon": "fa-landmark",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": ["Direitos e Garantias Fundamentais (Art. 5º)"]
            },
            {
                "name": "Direito Administrativo",
                "category": "Jurídica",
                "color": "#06b6d4",
                "icon": "fa-building-columns",
                "target_hours": 45.0,
                "weight": 2.5,
                "topics": ["Princípios, Poderes e Atos Administrativos"]
            }
        ]
    }
}

DEFAULT_PLATFORMS = [
    ("Tec Concursos", "https://www.tecconcursos.com.br", "Banco de Questões", "fa-crosshairs", "#3b82f6", "Banco de questões avançado com filtros por banca.", 1),
    ("QConcursos", "https://www.qconcursos.com", "Banco de Questões", "fa-check-double", "#10b981", "Questões comentadas pela comunidade e professores.", 1),
    ("Projeto Caveira", "https://projetocaveira.com.br", "Simulados", "fa-skull", "#ef4444", "Simulados inéditos focados nas carreiras policiais.", 1),
    ("Planalto - Legislação Federal", "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm", "Jurisprudência", "fa-scale-balanced", "#f59e0b", "Texto oficial atualizado da CF/88, CP, CPP e Leis Especiais.", 1),
]
