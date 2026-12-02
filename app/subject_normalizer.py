"""
Desagrupamento e padronização automática de disciplinas (sem perda de histórico).
Garante que contas existentes que tinham matérias agrupadas (ex.: "Direitos Humanos, Medicina Legal & RLM",
"Direito Constitucional & Administrativo", "Noções de Medicina Legal & Criminalística", etc.)
tenham cada matéria separada individualmente preservando 100% das sessões de estudo, tópicos,
revisões espaçadas e caderno de erros.
"""

import re
import unicodedata


def norm_key(text: str) -> str:
    t = unicodedata.normalize("NFKD", (text or "").strip().lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"\s+", " ", t)
    return t


CANONICAL_SUBJECTS = {
    "Língua Portuguesa": {
        "category": "Básica",
        "color": "#10b981",
        "icon": "fa-book-bookmark",
        "target_hours": 50.0,
        "weight": 3.0,
        "topics": [
            "Interpretação e Compreensão de Textos",
            "Ortografia, Acentuação e Classes de Palavras",
            "Sintaxe, Concordância, Regência e Crase",
            "Pontuação e Redação Oficial",
        ],
    },
    "Raciocínio Lógico": {
        "category": "Básica",
        "color": "#eab308",
        "icon": "fa-brain",
        "target_hours": 40.0,
        "weight": 2.0,
        "topics": [
            "Lógica Proposicional: Proposições Simples e Compostas, Conectivos",
            "Tabelas-Verdade, Equivalências e Negações Lógicas (De Morgan)",
            "Diagramas Lógicos, Conjuntos e Argumentação",
            "Análise Combinatória e Probabilidade",
        ],
    },
    "Matemática": {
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
            "Geometria Plana e Espacial Básica",
        ],
    },
    "Estatística": {
        "category": "Básica",
        "color": "#0ea5e9",
        "icon": "fa-chart-line",
        "target_hours": 45.0,
        "weight": 2.5,
        "topics": [
            "Estatística Descritiva (Média, Mediana, Moda, Variância e Desvio Padrão)",
            "Probabilidade Condicional, Teorema de Bayes e Variáveis Aleatórias",
            "Distribuições de Probabilidade (Binomial, Poisson e Normal)",
            "Amostragem, Estimação, Testes de Hipóteses e Regressão Linear",
        ],
    },
    "Informática": {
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
            "Editores de Texto e Planilhas Eletrônicas",
        ],
    },
    "Atualidades e Conhecimentos Regionais": {
        "category": "Básica",
        "color": "#14b8a6",
        "icon": "fa-earth-americas",
        "target_hours": 25.0,
        "weight": 1.5,
        "topics": [
            "História e Formação Política do Estado",
            "Geografia Física, Humana e Econômica Regional",
            "Atualidades Nacionais e Segurança Pública",
        ],
    },
    "Direito Constitucional": {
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
            "Organização do Estado e Poder Executivo",
        ],
    },
    "Direito Administrativo": {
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
            "Improbidade Administrativa (Lei 8.429/92) e Licitações (Lei 14.133/21)",
        ],
    },
    "Direito Penal": {
        "category": "Jurídica",
        "color": "#ef4444",
        "icon": "fa-handcuffs",
        "target_hours": 60.0,
        "weight": 3.0,
        "topics": [
            "Aplicação da Lei Penal e Teoria do Crime",
            "Ilicitude, Culpabilidade e Concurso de Pessoas",
            "Crimes contra a Pessoa e contra o Patrimônio",
            "Crimes contra a Dignidade Sexual e Administração Pública",
        ],
    },
    "Direito Penal Militar": {
        "category": "Jurídica",
        "color": "#dc2626",
        "icon": "fa-shield-halved",
        "target_hours": 40.0,
        "weight": 2.5,
        "topics": [
            "Aplicação da Lei Penal Militar e Crime Militar em Tempo de Paz (Art. 9º CPM)",
            "Imputabilidade, Concurso de Agentes e Penas no CPM",
            "Crimes Militares contra a Autoridade ou Disciplina Militar",
            "Crimes contra o Serviço Militar e o Dever Militar",
        ],
    },
    "Direito Processual Penal": {
        "category": "Jurídica",
        "color": "#f97316",
        "icon": "fa-scale-balanced",
        "target_hours": 60.0,
        "weight": 3.0,
        "topics": [
            "Inquérito Policial (Instauração, Prazos e Diligências)",
            "Ação Penal, Provas e Cadeia de Custódia",
            "Prisão em Flagrante, Preventiva, Temporária e Audiência de Custódia",
            "Medidas Cautelares Diversas da Prisão e Juiz das Garantias",
        ],
    },
    "Direito Processual Penal Militar": {
        "category": "Jurídica",
        "color": "#ea580c",
        "icon": "fa-gavel",
        "target_hours": 30.0,
        "weight": 2.0,
        "topics": [
            "Polícia Judiciária Militar e Inquérito Policial Militar (IPM)",
            "Prisão em Flagrante, Preventiva e Menagem no CPPM",
            "Competência da Justiça Militar Estadual",
        ],
    },
    "Legislação Penal Especial": {
        "category": "Jurídica",
        "color": "#8b5cf6",
        "icon": "fa-gun",
        "target_hours": 50.0,
        "weight": 2.5,
        "topics": [
            "Lei de Drogas (11.343/06) e Estatuto do Desarmamento (10.826/03)",
            "Abuso de Autoridade (13.869/19) e Organizações Criminosas (12.850/13)",
            "Crimes Hediondos (8.072/90), Tortura (9.455/97) e Lei Maria da Penha (11.340/06)",
            "Interceptação Telefônica e Telemática (Lei 9.296/96)",
        ],
    },
    "Direitos Humanos": {
        "category": "Específica",
        "color": "#ec4899",
        "icon": "fa-hand-holding-heart",
        "target_hours": 35.0,
        "weight": 1.5,
        "topics": [
            "Conceito, Evolução Histórica e Características dos Direitos Humanos",
            "Declaração Universal dos Direitos Humanos (DUDH)",
            "Pacto de San José da Costa Rica (Convenção Americana)",
            "Direitos Humanos na CF/88 e Uso Diferenciado da Força",
        ],
    },
    "Medicina Legal": {
        "category": "Específica",
        "color": "#14b8a6",
        "icon": "fa-microscope",
        "target_hours": 35.0,
        "weight": 1.5,
        "topics": [
            "Introdução à Medicina Legal e Documentos Médico-Legais",
            "Traumatologia Forense (Instrumentos e Lesões)",
            "Tanatologia Forense (Sinais de Morte e Cronotanatognose)",
            "Asfixiologia Forense",
        ],
    },
    "Criminalística": {
        "category": "Específica",
        "color": "#0ea5e9",
        "icon": "fa-fingerprint",
        "target_hours": 30.0,
        "weight": 1.5,
        "topics": [
            "Criminalística de Campo: Local de Crime (Isolamento e Preservação)",
            "Vestígios, Evidências, Indícios e Cadeia de Custódia Material",
            "Balística Forense e Identificação Papiloscópica",
        ],
    },
    "Estatuto da Polícia Civil": {
        "category": "Específica",
        "color": "#f59e0b",
        "icon": "fa-id-badge",
        "target_hours": 30.0,
        "weight": 1.5,
        "topics": [
            "Lei Orgânica Nacional das Polícias Civis (Lei 14.735/2023)",
            "Estatuto da Polícia Civil Estadual (Provimento, Deveres e Regime Disciplinar)",
            "Estrutura Orgânica da Segurança Pública Estadual",
        ],
    },
    "Estatuto da PC-TO": {
        "category": "Específica",
        "color": "#f59e0b",
        "icon": "fa-id-badge",
        "target_hours": 30.0,
        "weight": 2.0,
        "topics": [
            "Estatuto dos Policiais Civis do Estado do Tocantins (Lei Estadual nº 1.654/2006: Provimento, Deveres e Regime Disciplinar)",
            "Estrutura Orgânica da Secretaria de Segurança Pública do Tocantins (SSP/TO) e Delegacias Regionais",
            "Lei Orgânica Nacional das Polícias Civis (Lei nº 14.735/2023)",
        ],
    },
    "Legislação Estadual do Tocantins": {
        "category": "Específica",
        "color": "#d97706",
        "icon": "fa-certificate",
        "target_hours": 25.0,
        "weight": 1.5,
        "topics": [
            "Estatuto dos Servidores Públicos Civis do Tocantins (Lei Estadual nº 1.818/2007: Direitos, Vantagens e Responsabilidades)",
            "Constituição do Estado do Tocantins (Disposições sobre a Administração e Segurança Pública)",
        ],
    },
    "História e Geografia do Tocantins": {
        "category": "Básica",
        "color": "#14b8a6",
        "icon": "fa-earth-americas",
        "target_hours": 25.0,
        "weight": 1.5,
        "topics": [
            "Formação Histórica do Tocantins (Movimentos Separatistas e Criação do Estado na CF/88)",
            "Geografia Física do Tocantins (Relevo, Clima, Vegetação e Bacias Hidrográficas Araguaia-Tocantins)",
            "Aspectos Econômicos, Demográficos, Culturais e Povos Tradicionais do Tocantins",
        ],
    },
    "Estatuto e Legislação PM": {
        "category": "Específica",
        "color": "#d97706",
        "icon": "fa-id-badge",
        "target_hours": 35.0,
        "weight": 2.0,
        "topics": [
            "Lei Orgânica Nacional das Polícias Militares (Lei 14.751/2023)",
            "Estatuto dos Policiais Militares do Estado (Ingresso, Hierarquia e Deveres)",
            "Código de Ética e Regulamento Disciplinar da PM",
        ],
    },
    "Legislação de Trânsito (CTB)": {
        "category": "Específica",
        "color": "#f43f5e",
        "icon": "fa-car-burst",
        "target_hours": 80.0,
        "weight": 3.5,
        "topics": [],
    },
    "Física": {
        "category": "Específica",
        "color": "#0ea5e9",
        "icon": "fa-atom",
        "target_hours": 40.0,
        "weight": 2.0,
        "topics": [],
    },
    "Lei de Execução Penal (LEP)": {
        "category": "Específica",
        "color": "#f59e0b",
        "icon": "fa-lock",
        "target_hours": 70.0,
        "weight": 3.5,
        "topics": [],
    },
}

# Renomeações/unificações diretas de disciplinas que representam 1 única matéria
SINGLE_ALIASES = {
    norm_key("Língua Portuguesa (PC-TO)"): "Língua Portuguesa",
    norm_key("Informática Policial & Investigação Digital"): "Informática",
    norm_key("Informática & Tecnologia da Informação"): "Informática",
    norm_key("Noções de Informática"): "Informática",
    norm_key("Raciocínio Lógico & Mat."): "Raciocínio Lógico",
    norm_key("Raciocínio Lógico & Matemático"): "Raciocínio Lógico",
    norm_key("Raciocínio Lógico-Matemático"): "Raciocínio Lógico",
    norm_key("Noções de Direitos Humanos"): "Direitos Humanos",
    norm_key("Direitos Humanos e Cidadania"): "Direitos Humanos",
    norm_key("Noções de Medicina Legal"): "Medicina Legal",
    norm_key("Noções de Criminalística"): "Criminalística",
    norm_key("Física Aplicada à Perícia de Acidentes"): "Física",
    norm_key("Legislação de Trânsito (CTB + CONTRAN)"): "Legislação de Trânsito (CTB)",
    norm_key("Lei de Execução Penal (LEP - Lei 7.210/84)"): "Lei de Execução Penal (LEP)",
}

# Limpeza de tópicos antigos que juntavam duas matérias numa mesma frase
GLUED_TOPIC_REWRITES = {
    norm_key("Traumatologia, Tanatologia Forense e Locais de Crime"): (
        "Medicina Legal",
        "Traumatologia e Tanatologia Forense",
    ),
    norm_key("Lógica Proposicional, Conjuntos e Estatuto da Polícia Civil Local"): (
        "Raciocínio Lógico",
        "Lógica Proposicional, Conjuntos e Argumentação",
    ),
}


def canonical_alias_name(name: str) -> str:
    k = norm_key(name)
    if k in SINGLE_ALIASES:
        return SINGLE_ALIASES[k]
    for cname in CANONICAL_SUBJECTS:
        if norm_key(cname) == k:
            return cname
    return (name or "").strip()


def _get_or_create_subject(cursor, user_id: int, canonical_name: str) -> int:
    target_norm = norm_key(canonical_name)
    cursor.execute("SELECT id, name FROM subjects WHERE user_id = ? ORDER BY id ASC", (user_id,))
    for r in cursor.fetchall():
        if norm_key(r["name"]) == target_norm:
            return r["id"]

    meta = CANONICAL_SUBJECTS[canonical_name]
    cursor.execute(
        """
        INSERT INTO subjects (user_id, name, category, color, icon, target_hours, weight)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            canonical_name,
            meta["category"],
            meta["color"],
            meta["icon"],
            meta["target_hours"],
            meta["weight"],
        ),
    )
    return cursor.lastrowid


def _ensure_default_topics(cursor, subject_id: int, canonical_name: str):
    meta = CANONICAL_SUBJECTS.get(canonical_name)
    if not meta or not meta["topics"]:
        return
    cursor.execute("SELECT name FROM topics WHERE subject_id = ?", (subject_id,))
    existing = {norm_key(r["name"]) for r in cursor.fetchall()}
    if len(existing) >= 2:
        # Já possui tópicos suficientes; apenas garante que não esteja quase vazia
        return
    for t_name in meta["topics"]:
        if norm_key(t_name) not in existing:
            cursor.execute("INSERT INTO topics (subject_id, name) VALUES (?, ?)", (subject_id, t_name))
            existing.add(norm_key(t_name))


def _move_or_merge_topic(cursor, topic_row, dest_subject_id: int, override_name: str = None):
    tid = topic_row["id"]
    t_name = (override_name or topic_row["name"] or "").strip()
    t_norm = norm_key(t_name)

    cursor.execute("SELECT * FROM topics WHERE subject_id = ?", (dest_subject_id,))
    dest_existing = None
    for r in cursor.fetchall():
        if norm_key(r["name"]) == t_norm and r["id"] != tid:
            dest_existing = r
            break

    if dest_existing is None:
        cursor.execute(
            "UPDATE topics SET subject_id = ?, name = ? WHERE id = ?",
            (dest_subject_id, t_name, tid),
        )
        cursor.execute("UPDATE study_sessions SET subject_id = ? WHERE topic_id = ?", (dest_subject_id, tid))
        cursor.execute("UPDATE revisions SET subject_id = ? WHERE topic_id = ?", (dest_subject_id, tid))
        cursor.execute("UPDATE error_notebook SET subject_id = ? WHERE topic_id = ?", (dest_subject_id, tid))
    else:
        keep_id = dest_existing["id"]
        merged_notes = dest_existing["notes"] or topic_row["notes"] or ""
        if dest_existing["notes"] and topic_row["notes"] and topic_row["notes"] not in dest_existing["notes"]:
            merged_notes = f"{dest_existing['notes']} | {topic_row['notes']}"
        cursor.execute(
            """
            UPDATE topics
            SET theory_completed = MAX(COALESCE(theory_completed, 0), ?),
                summary_completed = MAX(COALESCE(summary_completed, 0), ?),
                questions_completed = MAX(COALESCE(questions_completed, 0), ?),
                notes = ?
            WHERE id = ?
            """,
            (
                topic_row["theory_completed"] or 0,
                topic_row["summary_completed"] or 0,
                topic_row["questions_completed"] or 0,
                merged_notes,
                keep_id,
            ),
        )
        cursor.execute(
            "UPDATE study_sessions SET subject_id = ?, topic_id = ? WHERE topic_id = ?",
            (dest_subject_id, keep_id, tid),
        )
        cursor.execute(
            "UPDATE revisions SET subject_id = ?, topic_id = ? WHERE topic_id = ?",
            (dest_subject_id, keep_id, tid),
        )
        cursor.execute(
            "UPDATE error_notebook SET subject_id = ?, topic_id = ? WHERE topic_id = ?",
            (dest_subject_id, keep_id, tid),
        )
        cursor.execute("DELETE FROM topics WHERE id = ?", (tid,))


def _merge_subject_into(cursor, src_subject_id: int, dest_subject_id: int):
    if src_subject_id == dest_subject_id:
        return
    cursor.execute("SELECT * FROM topics WHERE subject_id = ? ORDER BY id ASC", (src_subject_id,))
    for t in cursor.fetchall():
        _move_or_merge_topic(cursor, t, dest_subject_id)

    cursor.execute("UPDATE study_sessions SET subject_id = ? WHERE subject_id = ?", (dest_subject_id, src_subject_id))
    cursor.execute("UPDATE revisions SET subject_id = ? WHERE subject_id = ?", (dest_subject_id, src_subject_id))
    cursor.execute("UPDATE error_notebook SET subject_id = ? WHERE subject_id = ?", (dest_subject_id, src_subject_id))
    cursor.execute("DELETE FROM subjects WHERE id = ?", (src_subject_id,))


def _classify_topic_for_bundle(bundle_key: str, text: str, has_pcto: bool) -> str:
    tk = norm_key(text)
    estatuto_pc_target = "Estatuto da PC-TO" if has_pcto else "Estatuto da Polícia Civil"

    if bundle_key == norm_key("Direito Constitucional & Administrativo"):
        if any(w in tk for w in ("poder", "atos admin", "improbidade", "8.112", "responsabilidade civil", "regime disciplinar", "licita", "14.133", "administrat")):
            return "Direito Administrativo"
        return "Direito Constitucional"

    if bundle_key == norm_key("Direitos Humanos, Medicina Legal & RLM"):
        if any(w in tk for w in ("dudh", "direitos humanos", "san jose", "forca", "vulnerave")):
            return "Direitos Humanos"
        if any(w in tk for w in ("traumatolog", "tanatolog", "medicina legal", "asfixiolog", "medico-lega")):
            return "Medicina Legal"
        if any(w in tk for w in ("local de crime", "locais de crime", "balistic", "criminalistic", "vestigio")):
            return "Criminalística"
        if any(w in tk for w in ("logica", "proposic", "conjunto", "probabilidade", "combinatoria")):
            return "Raciocínio Lógico"
        if "estatuto" in tk:
            return estatuto_pc_target
        return "Direitos Humanos"

    if bundle_key in (norm_key("Noções de Medicina Legal & Criminalística"), norm_key("Medicina Legal & Criminalística")):
        if any(w in tk for w in ("criminalistic", "local de crime", "locais de crime", "balistic", "vestigio", "isolamento", "armas de fogo")):
            return "Criminalística"
        return "Medicina Legal"

    if bundle_key == norm_key("Legislação do Tocantins & Estatuto da PC-TO"):
        if any(w in tk for w in ("historica", "geografica", "criacao do estado", "ciclos economicos", "bacias hidrograficas", "demografia")):
            return "História e Geografia do Tocantins"
        if any(w in tk for w in ("1.818", "servidores publicos civis", "constituicao do estado")):
            return "Legislação Estadual do Tocantins"
        return "Estatuto da PC-TO"

    if bundle_key == norm_key("Raciocínio Lógico & Matemática"):
        if any(w in tk for w in ("razao", "proporcao", "regra de tres", "porcentagem", "equac", "sistemas lineares", "aritmetic", "geometria", "juros")):
            return "Matemática"
        return "Raciocínio Lógico"

    if bundle_key == norm_key("Estatística & Raciocínio Lógico"):
        if any(w in tk for w in ("estatistic", "media", "mediana", "variancia", "desvio", "binomial", "poisson", "normal", "inferencia", "amostragem", "regressao", "probabilidade condicional")):
            return "Estatística"
        return "Raciocínio Lógico"

    if bundle_key == norm_key("Direito Penal & Processual Penal"):
        if any(w in tk for w in ("inquerito", "prisao", "prisoes", "flagrante", "preventiva", "temporaria", "provas", "cadeia de custodia", "acao penal", "cautelar", "audiencia de custodia")):
            return "Direito Processual Penal"
        return "Direito Penal"

    if bundle_key == norm_key("Direito Penal & Penal Militar"):
        if any(w in tk for w in ("militar", "cpm", "art. 9", "autoridade, disciplina")):
            return "Direito Penal Militar"
        return "Direito Penal"

    if bundle_key == norm_key("Direito Processual Penal & Militar"):
        if any(w in tk for w in ("militar", "ipm", "justica militar", "cppm", "menagem")):
            return "Direito Processual Penal Militar"
        return "Direito Processual Penal"

    if bundle_key == norm_key("Legislação Extravagante & Direitos Humanos"):
        if any(w in tk for w in ("direitos humanos", "declaracao universal", "dudh", "forca")):
            return "Direitos Humanos"
        if any(w in tk for w in ("estatuto dos policiais militares", "pm", "militar")):
            return "Estatuto e Legislação PM"
        return "Legislação Penal Especial"

    if bundle_key == norm_key("Legislação Especial & Direitos Humanos"):
        if any(w in tk for w in ("direitos humanos", "san jose", "dudh", "cf/88")):
            return "Direitos Humanos"
        return "Legislação Penal Especial"

    if bundle_key == norm_key("Informática & Atualidades"):
        if any(w in tk for w in ("geografia", "historia", "atualidades")):
            return "Atualidades e Conhecimentos Regionais"
        return "Informática"

    if bundle_key == norm_key("Informática & Raciocínio Lógico"):
        if any(w in tk for w in ("logica", "proposic", "conjunto", "porcentagem", "probabilidade")):
            return "Raciocínio Lógico"
        return "Informática"

    return "Direito Constitucional"


def _targets_for_bundle(bundle_key: str, has_pcto: bool):
    estatuto_pc_target = "Estatuto da PC-TO" if has_pcto else "Estatuto da Polícia Civil"
    mapping = {
        norm_key("Direito Constitucional & Administrativo"): ["Direito Constitucional", "Direito Administrativo"],
        norm_key("Direitos Humanos, Medicina Legal & RLM"): [
            "Direitos Humanos",
            "Medicina Legal",
            "Criminalística",
            "Raciocínio Lógico",
            estatuto_pc_target,
        ],
        norm_key("Noções de Medicina Legal & Criminalística"): ["Medicina Legal", "Criminalística"],
        norm_key("Medicina Legal & Criminalística"): ["Medicina Legal", "Criminalística"],
        norm_key("Legislação do Tocantins & Estatuto da PC-TO"): [
            "Estatuto da PC-TO",
            "Legislação Estadual do Tocantins",
            "História e Geografia do Tocantins",
        ],
        norm_key("Raciocínio Lógico & Matemática"): ["Raciocínio Lógico", "Matemática"],
        norm_key("Estatística & Raciocínio Lógico"): ["Estatística", "Raciocínio Lógico"],
        norm_key("Direito Penal & Processual Penal"): ["Direito Penal", "Direito Processual Penal"],
        norm_key("Direito Penal & Penal Militar"): ["Direito Penal", "Direito Penal Militar"],
        norm_key("Direito Processual Penal & Militar"): ["Direito Processual Penal", "Direito Processual Penal Militar"],
        norm_key("Legislação Extravagante & Direitos Humanos"): [
            "Legislação Penal Especial",
            "Direitos Humanos",
            "Estatuto e Legislação PM",
        ],
        norm_key("Legislação Especial & Direitos Humanos"): ["Legislação Penal Especial", "Direitos Humanos"],
        norm_key("Informática & Atualidades"): ["Informática", "Atualidades e Conhecimentos Regionais"],
        norm_key("Informática & Raciocínio Lógico"): ["Informática", "Raciocínio Lógico"],
    }
    return mapping.get(bundle_key)


def ungroup_user_subjects(cursor, user_id: int) -> int:
    """
    Desagrupa e deduplica matérias de um usuário específico sem perda de dados.
    Retorna a quantidade de matérias agrupadas/duplicadas que foram normalizadas.
    """
    changes = 0
    cursor.execute("SELECT * FROM subjects WHERE user_id = ? ORDER BY id ASC", (user_id,))
    rows = cursor.fetchall()
    if not rows:
        return 0

    has_pcto = any(
        "pc-to" in norm_key(r["name"]) or "tocantins" in norm_key(r["name"])
        for r in rows
    )

    # Passo 1: Normalizar nomes individuais legados (ex: "Noções de Direitos Humanos" -> "Direitos Humanos")
    # Se o usuário já possuir a matéria canônica, mescla sem perder nada; senão apenas renomeia.
    cursor.execute("SELECT * FROM subjects WHERE user_id = ? ORDER BY id ASC", (user_id,))
    for s in cursor.fetchall():
        sk = norm_key(s["name"])
        if sk in SINGLE_ALIASES:
            target_name = SINGLE_ALIASES[sk]
            cursor.execute("SELECT id, name FROM subjects WHERE user_id = ? AND id != ? ORDER BY id ASC", (user_id, s["id"]))
            existing_target = next((r for r in cursor.fetchall() if norm_key(r["name"]) == norm_key(target_name)), None)
            if existing_target:
                _merge_subject_into(cursor, s["id"], existing_target["id"])
            else:
                cursor.execute("UPDATE subjects SET name = ? WHERE id = ?", (target_name, s["id"]))
            changes += 1

    # Passo 2: Desmembrar matérias agrupadas (2-em-1, 3-em-1, etc.)
    cursor.execute("SELECT * FROM subjects WHERE user_id = ? ORDER BY id ASC", (user_id,))
    for s in cursor.fetchall():
        bkey = norm_key(s["name"])
        targets = _targets_for_bundle(bkey, has_pcto=has_pcto)
        if not targets:
            continue

        target_ids = {t_name: _get_or_create_subject(cursor, user_id, t_name) for t_name in targets}
        primary_target_id = target_ids[targets[0]]

        # Migrar tópicos da matéria agrupada para cada matéria individual correspondente
        cursor.execute("SELECT * FROM topics WHERE subject_id = ? ORDER BY id ASC", (s["id"],))
        for t in cursor.fetchall():
            tk = norm_key(t["name"])
            if tk in GLUED_TOPIC_REWRITES:
                dest_cname, clean_topic_title = GLUED_TOPIC_REWRITES[tk]
                dest_sid = target_ids.get(dest_cname, primary_target_id)
                _move_or_merge_topic(cursor, t, dest_sid, override_name=clean_topic_title)
            else:
                dest_cname = _classify_topic_for_bundle(bkey, t["name"], has_pcto=has_pcto)
                dest_sid = target_ids.get(dest_cname, primary_target_id)
                _move_or_merge_topic(cursor, t, dest_sid)

        # Migrar sessões, revisões e erros órfãos de tópico (topic_id IS NULL) classificando pelas notas/título
        cursor.execute("SELECT id, notes FROM study_sessions WHERE subject_id = ?", (s["id"],))
        for r in cursor.fetchall():
            dest_cname = _classify_topic_for_bundle(bkey, r["notes"] or "", has_pcto=has_pcto)
            cursor.execute("UPDATE study_sessions SET subject_id = ? WHERE id = ?", (target_ids.get(dest_cname, primary_target_id), r["id"]))

        cursor.execute("SELECT id, title, notes FROM revisions WHERE subject_id = ?", (s["id"],))
        for r in cursor.fetchall():
            dest_cname = _classify_topic_for_bundle(bkey, f"{r['title'] or ''} {r['notes'] or ''}", has_pcto=has_pcto)
            cursor.execute("UPDATE revisions SET subject_id = ? WHERE id = ?", (target_ids.get(dest_cname, primary_target_id), r["id"]))

        cursor.execute("SELECT id, question_statement, bizu_notes FROM error_notebook WHERE subject_id = ?", (s["id"],))
        for r in cursor.fetchall():
            dest_cname = _classify_topic_for_bundle(bkey, f"{r['question_statement'] or ''} {r['bizu_notes'] or ''}", has_pcto=has_pcto)
            cursor.execute("UPDATE error_notebook SET subject_id = ? WHERE id = ?", (target_ids.get(dest_cname, primary_target_id), r["id"]))

        # Garantir que todas as matérias individuais resultantes tenham sua árvore de tópicos completa
        for t_name, dest_sid in target_ids.items():
            _ensure_default_topics(cursor, dest_sid, t_name)

        # Remover a matéria agrupada antiga somente após todos os vínculos terem sido migrados
        cursor.execute("DELETE FROM subjects WHERE id = ?", (s["id"],))
        changes += 1

    # Passo 3: Deduplicar caso haja duas matérias com exatamente o mesmo nome normalizado no mesmo usuário
    cursor.execute("SELECT id, name FROM subjects WHERE user_id = ? ORDER BY id ASC", (user_id,))
    seen = {}
    for s in cursor.fetchall():
        nk = norm_key(s["name"])
        if nk in seen:
            _merge_subject_into(cursor, s["id"], seen[nk])
            changes += 1
        else:
            seen[nk] = s["id"]

    return changes


def ungroup_all_users_subjects(cursor) -> int:
    cursor.execute("SELECT DISTINCT COALESCE(user_id, 1) AS uid FROM subjects")
    uids = [r["uid"] for r in cursor.fetchall()]
    total = 0
    for uid in uids:
        total += ungroup_user_subjects(cursor, uid)
    return total
