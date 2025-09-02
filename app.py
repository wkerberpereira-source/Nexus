from js import document, window, localStorage


def ensure_login():
    try:
        if localStorage.getItem('nexus_logged_in') != 'true':
            window.location.replace('login.html')
    except Exception:
        # Caso localStorage não esteja disponível, segue
        pass


def set_title():
    try:
        document.title = 'Organograma - 22º BPM | Nexus'
    except Exception:
        pass


def handle_logout(evt=None):
    try:
        localStorage.setItem('nexus_logged_in', 'false')
    except Exception:
        pass
    window.location.href = 'login.html'


def handle_nav_organograma(evt=None):
    window.location.href = 'index.html'


def handle_nav_cadastrar_militar(evt=None):
    # Navega para a rota de cadastro (Python) e renderiza a tela
    try:
        window.location.hash = '#cadastro-militar'
    except Exception:
        pass
    try:
        router()
    except Exception:
        pass


def toggle_sidebar(evt=None):
    sb = document.getElementById('sidebar')
    if not sb:
        return
    collapsed = (sb.getAttribute('data-collapsed') == 'true')
    btn = document.getElementById('sidebar-toggle')
    if collapsed:
        sb.setAttribute('data-collapsed', 'false')
        sb.style.width = '18rem'
        labels = document.querySelectorAll('#sidebar .label')
        for i in range(labels.length):
            labels.item(i).style.display = ''
        if btn:
            btn.textContent = '<>'
    else:
        sb.setAttribute('data-collapsed', 'true')
        sb.style.width = '5rem'
        labels = document.querySelectorAll('#sidebar .label')
        for i in range(labels.length):
            labels.item(i).style.display = 'none'
        if btn:
            btn.textContent = '>'

def initials_from_name(name: str) -> str:
    if not name:
        return "?"
    parts = [p for p in name.strip().split() if p]
    if not parts:
        return "?"
    if len(parts) == 1:
        return parts[0][0:2].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def avatar_foto(nome: str, fotoUrl: str | None = None, size: int = 56, status: str | None = None, tooltip: str | None = None) -> str:
    ring = ""
    if status == "indisponivel":
        ring = " ring-2 ring-amber-500"
    elif status == "respondendo":
        ring = " ring-2 ring-blue-500"
    elif status == "vaga":
        ring = " ring-2 ring-gray-300"
    title = nome if not tooltip else f"{nome} — {tooltip}"
    base = f"rounded-full shadow border-2 border-white overflow-hidden bg-gray-200 flex items-center justify-center text-gray-700 font-semibold{ring}"
    style = f"width:{size}px; height:{size}px;"
    if fotoUrl:
        return f'<img src="{fotoUrl}" alt="{nome}" aria-label="{nome}" title="{title}" class="{base}" style="{style} object-fit: cover;" />'
    ini = initials_from_name(nome)
    font = "text-base"
    if size >= 64:
        font = "text-lg"
    return f'<div class="{base} {font}" style="{style}" aria-label="{nome}" title="{title}" data-testid="card-chefe-avatar">{ini}</div>'


def badge_estado(tipo: str, texto: str | None = None) -> str:
    if tipo == "respondendo":
        cls = "bg-blue-100 text-blue-700"
        txt = texto or "Respondendo"
    elif tipo == "indisponivel":
        cls = "bg-amber-100 text-amber-700"
        txt = texto or "Indisponível"
    else:
        cls = "bg-gray-100 text-gray-600"
        txt = texto or "Vaga"
    return f'<span class="{cls} text-xs px-2 py-0.5 rounded-full w-fit">{txt}</span>'


def card_botao_unidade(tipo: str, titulo: str, chefes: list[dict], testid: str, hash_dest: str, aria_label: str | None = None) -> str:
    bg_color = "#1f1340" if tipo == "batalhao" else "#2b2b2b"
    cols = "grid-cols-2" if tipo == "batalhao" else "grid-cols-1"
    items_html = []
    for ch in chefes:
        nome = ch.get("nome") or "Vaga"
        foto = ch.get("fotoUrl") or None
        state = ch.get("state") or ("vaga" if not ch.get("nome") else "ok")
        cargo = ch.get("cargo", "")
        grad = ch.get("graduacao", "")
        resp_por = ch.get("respondendoPor")

        avatar = avatar_foto(nome if nome != "Vaga" else cargo, fotoUrl=foto, size=56, status=state)
        badge = ""
        if state == "respondendo":
            badge = badge_estado("respondendo", f"Resp: {resp_por}" if resp_por else "Respondendo")
        elif state == "indisponivel":
            badge = badge_estado("indisponivel", "Indisponível")
        elif state == "vaga":
            badge = badge_estado("vaga", "Vaga")

        item = (
            f'<div class="flex items-center gap-3">'
            f'{avatar}'
            f'<div>'
            f'<div class="text-sm font-medium opacity-90">{cargo}</div>'
            f'<div class="text-xs opacity-80">{grad}</div>'
            f'<div class="text-sm mt-0.5">{nome if nome else "Vaga"}</div>'
            f'{(f"<div class=\"mt-1\">{badge}</div>") if badge else ""}'
            f'</div>'
            f'</div>'
        )
        items_html.append(item)

    aria = aria_label or (f"{titulo} — " + ", ".join([c.get("cargo", "") for c in chefes]))
    return (
        f'<div class="rounded-2xl shadow-lg cursor-pointer transition hover:opacity-95 px-5 py-4 text-white focus:outline-none focus:ring-2 focus:ring-purple-400" style="background:{bg_color};" '
        f'role="button" tabindex="0" aria-label="{aria}" data-testid="{testid}" data-hash="{hash_dest}">'
        f'<div class="text-base font-semibold mb-3">{titulo}</div>'
        f'<div class="grid {cols} gap-4">{"".join(items_html)}</div>'
        f'</div>'
    )


def add_card_handlers():
    # Anexa manipuladores de clique/acessibilidade aos cards
    for testid in ("btl-card", "cia-card-1", "cia-card-2", "cia-card-3"):
        el = document.querySelector(f"[data-testid='{testid}']")
        if not el:
            continue

        def on_click(evt, _el=el):
            h = _el.getAttribute('data-hash')
            if h:
                window.location.hash = h

        def on_keydown(evt, _on_click=on_click):
            key = getattr(evt, 'key', '')
            if key in ('Enter', ' '):
                evt.preventDefault()
                _on_click(evt)

        el.addEventListener('click', on_click)
        el.addEventListener('keydown', on_keydown)


def render_organogram_cards():
    # Mock de dados conforme especificação
    dadosTopo = {
        "batalhao": {
            "titulo": "22º BPM",
            "chefes": [
                {"cargo": "Comandante", "graduacao": "Ten Cel PM", "nome": "TC Fulano", "fotoUrl": "", "state": "ok"},
                {"cargo": "Subcomandante", "graduacao": "Maj PM", "nome": "", "state": "vaga"},
            ],
        },
        "cias": [
            {"titulo": "1ª CIA", "chefe": {"cargo": "Comandante da Cia", "graduacao": "Cap PM", "nome": "Cap A", "state": "ok"}},
            {"titulo": "2ª CIA", "chefe": {"cargo": "Comandante da Cia", "graduacao": "Cap PM", "nome": "Cap B", "state": "respondendo", "respondendoPor": "1º Ten B1"}},
            {"titulo": "3ª CIA", "chefe": {"cargo": "Comandante da Cia", "graduacao": "Cap PM", "nome": "", "state": "vaga"}},
        ],
    }

    top_card = card_botao_unidade(
        tipo="batalhao",
        titulo=dadosTopo["batalhao"]["titulo"],
        chefes=dadosTopo["batalhao"]["chefes"],
        testid="btl-card",
        hash_dest="#batalhao",
        aria_label="Abrir 22º BPM",
    )

    cia_cards = []
    for idx, cia in enumerate(dadosTopo["cias"], start=1):
        card = card_botao_unidade(
            tipo="cia",
            titulo=cia["titulo"],
            chefes=[cia["chefe"]],
            testid=f"cia-card-{idx}",
            hash_dest=f"#cia-{idx}",
        )
        cia_cards.append(card)

    connectors = (
        "<svg viewBox='0 0 960 140' xmlns='http://www.w3.org/2000/svg' class='w-full my-4'>"
        "<line x1='480' y1='10' x2='480' y2='70' stroke='#A27AD6' stroke-width='3' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "<line x1='220' y1='70' x2='740' y2='70' stroke='#A27AD6' stroke-width='3' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "<line x1='320' y1='70' x2='320' y2='130' stroke='#A27AD6' stroke-width='3' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "<line x1='480' y1='70' x2='480' y2='130' stroke='#A27AD6' stroke-width='3' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "<line x1='640' y1='70' x2='640' y2='130' stroke='#A27AD6' stroke-width='3' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "</svg>"
    )

    html = (
        f"<div class='org-chart'>"
        f"<div class='flex justify-center mb-2'>{top_card}</div>"
        f"{connectors}"
        f"<div class='grid grid-cols-1 sm:grid-cols-3 gap-6'>{''.join(cia_cards)}</div>"
        f"</div>"
    )

    container = document.getElementById('org-container')
    if container:
        container.innerHTML = html
        add_card_handlers()


def render_cadastro_militar():
    # Placeholder simples em Python para a tela de cadastro
    html = (
        "<div class='max-w-5xl mx-auto'>"
        "  <div class='mb-4'>"
        "    <div class='text-2xl font-bold'>Cadastrar Militar</div>"
        "    <div class='text-muted'>Tela em Python. Posso migrar o wizard completo do JS para cá, mantendo validações e etapas.</div>"
        "  </div>"
        "  <div class='card p-6'>"
        "    <div class='text-sm text-gray-700'>"
        "      Clique em 'Organograma' para voltar, ou autorize a migração do wizard para Python para habilitar o fluxo completo de cadastro aqui." 
        "    </div>"
        "  </div>"
        "</div>"
    )
    container = document.getElementById('org-container')
    if container:
        container.innerHTML = html


def render_cia1():
    # Dados da 1ª Companhia (Seção de Comando + Pelotões 1º a 5º lado a lado)
    cia = {
        'titulo': '1ª Companhia',
        'comando': {
            'chefe': [{'graduacao': 'Cap PM'}],
        },
        'secao_comando': {
            'nome': 'Seção de Comando',
            'funcoes': [
                { 'titulo': 'Escalante', 'slots': [ {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'} ] },
                { 'titulo': 'C1',        'slots': [ {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'} ] },
                { 'titulo': 'C3',        'slots': [ {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'} ] },
                { 'titulo': 'C4',        'slots': [ {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'} ] },
            ],
        },
        'pelotoes': [
            {
                'nome': '1º Pelotão — Sede',
                'funcoes': [
                    { 'titulo': 'Comandante do Pelotão', 'slots': [{'graduacao': '1º Ten PM'}] },
                    { 'titulo': 'GPM 1 — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 6
                    )},
                    { 'titulo': 'GPM 2 — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 7
                    )},
                    { 'titulo': 'GPM 3 — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 7
                    )},
                    { 'titulo': 'GPM 4 — Sede — Motos', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 8
                    )},
                ],
            },
            {
                'nome': '2º Pelotão — Sede',
                'funcoes': [
                    { 'titulo': 'Comandante do Pelotão', 'slots': [{'graduacao': '1º Ten PM'}] },
                    { 'titulo': '1º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 6
                    )},
                    { 'titulo': '2º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 7
                    )},
                    { 'titulo': '3º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 1 + [{'graduacao': 'Sd PM'}] * 7
                    )},
                    { 'titulo': '4º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 1 + [{'graduacao': '3º Sgt PM'}] * 1 + [{'graduacao': 'Sd PM'}] * 6
                    )},
                ],
            },
            {
                'nome': '3º Pelotão — Santa Clara do Sul',
                'funcoes': [
                    { 'titulo': 'Comandante do Pelotão', 'slots': [{'graduacao': '1º Ten PM'}] },
                    { 'titulo': '1º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 1 + [{'graduacao': 'Sd PM'}] * 8
                    )},
                    { 'titulo': '2º GPM — Canudos do Vale', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                    { 'titulo': '3º GPM — Forquetinha', 'slots': (
                        [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                    { 'titulo': '4º GPM — Sério', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 1 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                ],
            },
            {
                'nome': '4º Pelotão — Cruzeiro do Sul',
                'funcoes': [
                    { 'titulo': 'Comandante do Pelotão', 'slots': [{'graduacao': '1º Ten PM'}] },
                    { 'titulo': '1º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 1 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                    { 'titulo': '2º GPM — Sede', 'slots': (
                        [{'graduacao': '2º Sgt PM'}] * 1 + [{'graduacao': 'Sd PM'}] * 4
                    )},
                ],
            },
            {
                'nome': '5º Pelotão — Força Tática (Sede)',
                'funcoes': [
                    { 'titulo': 'Comandante da Força Tática', 'slots': [{'graduacao': '1º Ten PM'}] },
                    { 'titulo': '1º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                    { 'titulo': '2º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 4
                    )},
                    { 'titulo': '3º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                    { 'titulo': '4º GPM — Sede', 'slots': (
                        [{'graduacao': '1º Sgt PM'}] + [{'graduacao': '2º Sgt PM'}] * 2 + [{'graduacao': 'Sd PM'}] * 5
                    )},
                ],
            },
        ],
    }

    # Card do cabeçalho da Cia
    top_card = card_botao_unidade(
        tipo='cia',
        titulo=cia['titulo'],
        chefes=[{'cargo': 'Comandante da Cia', 'graduacao': 'Cap PM', 'nome': ''}],
        testid='cia-card-1',
        hash_dest='#cia-1',
        aria_label='Abrir 1ª Companhia'
    )

    # Enriquecer slots com lotações para exibir ocupantes (fazendo comparação accent-insensitive)
    try:
        import json, unicodedata, re
        lot_raw = localStorage.getItem('nexus:lotacoes')
        lotacoes = json.loads(lot_raw) if lot_raw else {}
    except Exception:
        lotacoes = {}

    def _norm(s: str) -> str:
        try:
            s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode('ascii')
        except Exception:
            s = str(s or '')
        s = s.replace('—', '-').lower().strip()
        return ' '.join(s.split())

    occs_map = {}
    try:
        for key, occ in (lotacoes or {}).items():
            parts = key.split('::')
            if len(parts) < 5:
                continue
            u, pel, func, grad, pos = parts[0], parts[1], parts[2], parts[3], parts[4]
            k = (_norm(u), _norm(pel), _norm(func), _norm(grad))
            arr = occs_map.get(k) or []
            arr.append(occ)
            occs_map[k] = arr
        for k, arr in occs_map.items():
            def _anti(a):
                try:
                    return int(re.sub(r'\D+', '', str(a.get('numAntiguidade',''))))
                except Exception:
                    return 999999
            arr.sort(key=_anti)
            occs_map[k] = arr
    except Exception:
        pass

    def enrich_funcoes(funcoes, unidade, pel_nome):
        enriched = []
        for f in funcoes:
            titulo = f.get('titulo') or f.get('nome') or ''
            counters = {}
            new_slots = []
            for s in f.get('slots', []):
                grad = s.get('graduacao') or s.get('grad') or ''
                idx = counters.get(grad, 0) + 1
                counters[grad] = idx
                occ_list = occs_map.get((_norm(unidade), _norm(pel_nome), _norm(titulo), _norm(grad))) or []
                ocup = occ_list[idx-1] if idx-1 < len(occ_list) else None
                new_slots.append({'graduacao': grad, 'ocupante': ocup})
            enriched.append({'titulo': titulo, 'slots': new_slots})
        return enriched

    sec_fun = enrich_funcoes(cia['secao_comando']['funcoes'], cia['titulo'], cia['secao_comando']['nome'])
    secao_comando_box = f"<div class='shrink-0' style='min-width: 420px'>{secao_card(cia['secao_comando']['nome'], sec_fun)}</div>"
    pel_cards = []
    for p in cia['pelotoes']:
        fun_enriched = enrich_funcoes(p.get('funcoes', []), cia['titulo'], p['nome'])
        pel_cards.append(f"<div class='shrink-0' style='min-width: 420px'>{secao_card(p['nome'], fun_enriched)}</div>")
    pelotoes_html = ''.join(pel_cards)

    connectors = (
        "<svg viewBox='0 0 960 80' xmlns='http://www.w3.org/2000/svg' class='w-full my-2'>"
        "<line x1='480' y1='10' x2='480' y2='70' stroke='#9966CC' stroke-width='2' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "</svg>"
    )

    html = (
        "<style>@keyframes fadeScale{from{opacity:0;transform:scale(.98)}to{opacity:1;transform:scale(1)}}</style>"
        f"<div id='cia1-view' class='org-chart' style='animation:fadeScale .25s ease forwards'>"
        f"<div class='flex justify-center mb-2'>{top_card}</div>"
        f"{connectors}"
        f"<div id='cia1-strip' class='w-full overflow-x-hidden pb-2'><div class='flex gap-6 px-4'>{secao_comando_box}{pelotoes_html}</div></div>"
        f"</div>"
        f"<div id='cia1-scrollbar' style='position:fixed; left:0; right:0; bottom:0; height:18px; overflow-x:auto; overflow-y:hidden; z-index:50;'><div id='cia1-scrollbar-inner' style='height:1px;'></div></div>"
    )

    container = document.getElementById('org-container')
    if container:
        container.innerHTML = html
        add_card_handlers()
        # Ajusta espaçamento inferior para não encobrir conteúdo pelo scrollbar fixo
        try:
            bar = document.getElementById('cia1-scrollbar')
            view = document.getElementById('cia1-view')
            def _adjust(evt=None):
                if not bar or not view:
                    return
                h = getattr(bar, 'offsetHeight', 0)
                try:
                    view.style.paddingBottom = f"{int(h) + 8}px"
                except Exception:
                    pass
            _adjust()
            window.addEventListener('resize', _adjust)
        except Exception:
            pass
        # Sincroniza barra fixa com a faixa principal (sem alterar layout)
        try:
            bar = document.getElementById('cia1-scrollbar')
            barInner = document.getElementById('cia1-scrollbar-inner')
            strip_scroller = document.getElementById('cia1-strip')
            def _sync_resize(evt=None):
                if not (bar and barInner and strip_scroller):
                    return
                try:
                    inner = getattr(strip_scroller, 'firstElementChild', None) or strip_scroller
                    content_w = getattr(inner, 'scrollWidth', getattr(strip_scroller, 'scrollWidth', 0))
                    strip_vw = getattr(strip_scroller, 'clientWidth', 0)
                    bar_vw = getattr(bar, 'clientWidth', 0)
                    target_w = int(content_w - strip_vw + bar_vw)
                    if target_w < content_w:
                        target_w = int(content_w)
                    barInner.style.width = f"{target_w + 2}px"
                except Exception:
                    pass
            def _sync_from_bar(evt=None):
                try:
                    strip_scroller.scrollLeft = bar.scrollLeft
                except Exception:
                    pass
            def _sync_from_strip(evt=None):
                try:
                    bar.scrollLeft = strip_scroller.scrollLeft
                except Exception:
                    pass
            bar.addEventListener('scroll', _sync_from_bar)
            strip_scroller.addEventListener('scroll', _sync_from_strip)
            window.addEventListener('resize', _sync_resize)
            _sync_resize()
        except Exception:
            pass

def slot_vaga(graduacao: str, ocupante: dict | None = None) -> str:
    nome = (ocupante or {}).get('nome') or 'Vaga'
    disponivel = (ocupante or {}).get('disponivel', True)
    respondendo = (ocupante or {}).get('respondendo')
    foto = (ocupante or {}).get('foto') or (ocupante or {}).get('fotoUrl')
    militar_id = (ocupante or {}).get('militarId')
    status = 'ok'
    badge = ''
    if nome == 'Vaga':
        status = 'vaga'
        badge = badge_estado('vaga', 'Vaga')
    elif not disponivel and respondendo:
        status = 'indisponivel'
        badge = badge_estado('respondendo', f'Resp: {respondendo}')
    avatar = avatar_foto(nome if nome != 'Vaga' else graduacao, fotoUrl=foto, size=48, status=status)
    return (
        f'<div class="flex items-center gap-2 p-2 rounded-lg border" style="border-color:#E5E7EB;">'
        f'{avatar}'
        f'<div>'
        f'<div class="text-xs opacity-80">{graduacao}</div>'
        f'<div class="text-sm">{nome}</div>'
        f'{(f"<div class=\"text-xs opacity-70\">IF: {militar_id}</div>") if (militar_id and nome != "Vaga") else ""}'
        f'{(f"<div class=\"mt-1\">{badge}</div>") if badge else ""}'
        f'</div>'
        f'</div>'
    )


def funcao_card(titulo: str, slots: list[dict]) -> str:
    slots_html = ''.join([slot_vaga(s.get('graduacao',''), s.get('ocupante')) for s in slots])
    return (
        f'<div class="bg-white rounded-xl shadow p-3">'
        f'<div class="text-sm font-semibold mb-2">{titulo}</div>'
        f'<div class="flex flex-col gap-2">{slots_html}</div>'
        f'</div>'
    )


def secao_card(nome: str, funcoes: list[dict]) -> str:
    funcoes_html = ''.join([funcao_card(f.get('titulo',''), f.get('slots', [])) for f in funcoes])
    return (
        f'<div class="rounded-2xl shadow p-4" style="background: rgba(153,102,204,0.06); border: 1px solid rgba(153,102,204,0.18);">'
        f'<div class="text-base font-semibold mb-3">{nome}</div>'
        f'<div class="grid grid-cols-1 gap-3">{funcoes_html}</div>'
        f'</div>'
    )


def render_batalhao_admin():
    # Modelo de dados administrativo do 22º BPM
    dados = {
        'titulo': '22º BPM',
        'comando': {
            'comandante': [{'graduacao': 'Ten Cel PM'}],
            'subcomandante': [{'graduacao': 'Maj PM'}],
        },
        'secoes': [
            {
                'nome': 'P1',
                'funcoes': [
                    {'titulo': 'Chefe', 'slots': [{'graduacao': 'Cap PM'}]},
                    {'titulo': 'Analista', 'slots': [{'graduacao': '1º Ten PM'}]},
                    {'titulo': 'Subseção Justiça e Disciplina', 'slots': [
                        {'graduacao': '1º Sgt PM'}, {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'}
                    ]},
                    {'titulo': 'Comunicação Social', 'slots': [
                        {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'}
                    ]},
                    {'titulo': 'Auxiliares', 'slots': [
                        {'graduacao': '1º Sgt PM'}, {'graduacao': '2º Sgt PM'}, {'graduacao': '2º Sgt PM'},
                        {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}
                    ]},
                ],
            },
            {
                'nome': 'P2',
                'funcoes': [
                    {'titulo': 'Chefe', 'slots': [{'graduacao': 'Cap PM'}]},
                    {'titulo': 'Auxiliares', 'slots': [
                        {'graduacao': '1º Sgt PM'},
                        {'graduacao': '2º Sgt PM'}, {'graduacao': '2º Sgt PM'}, {'graduacao': '2º Sgt PM'},
                        {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}
                    ]},
                ],
            },
            {
                'nome': 'P3',
                'funcoes': [
                    {'titulo': 'Chefe', 'slots': [{'graduacao': 'Cap PM'}]},
                    {'titulo': 'Subseção Controle Operacional', 'slots': [
                        {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}
                    ]},
                    {'titulo': 'Auxiliares', 'slots': [
                        {'graduacao': '1º Sgt PM'}, {'graduacao': '2º Sgt PM'}, {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'}
                    ]},
                ],
            },
            {
                'nome': 'P4',
                'funcoes': [
                    {'titulo': 'Chefe', 'slots': [{'graduacao': 'Cap PM'}]},
                    {'titulo': 'Auxiliares', 'slots': [
                        {'graduacao': '1º Sgt PM'}, {'graduacao': '2º Sgt PM'}, {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}, {'graduacao': 'Sd PM'}
                    ]},
                ],
            },
        ],
    }

    # Card do Batalhão centralizado
    top_card = card_botao_unidade(
        tipo='batalhao',
        titulo=dados['titulo'],
        chefes=[
            {'cargo': 'Comandante', 'graduacao': 'Ten Cel PM', 'nome': ''},
            {'cargo': 'Subcomandante', 'graduacao': 'Maj PM', 'nome': ''},
        ],
        testid='btl-card',
        hash_dest='#batalhao',
        aria_label='Abrir 22º BPM'
    )

    secoes_html = ''.join([secao_card(sec['nome'], sec['funcoes']) for sec in dados['secoes']])

    connectors = (
        "<svg viewBox='0 0 960 80' xmlns='http://www.w3.org/2000/svg' class='w-full my-2'>"
        "<line x1='480' y1='10' x2='480' y2='70' stroke='#9966CC' stroke-width='2' stroke-linecap='round' stroke-dasharray='6,6'/>"
        "</svg>"
    )

    html = (
        f"<div class='org-chart'>"
        f"<div class='flex justify-center mb-2'>{top_card}</div>"
        f"{connectors}"
        f"<div class='grid grid-cols-1 md:grid-cols-2 gap-6'>{secoes_html}</div>"
        f"</div>"
    )

    container = document.getElementById('org-container')
    if container:
        container.innerHTML = html
        add_card_handlers()


def router(evt=None):
    try:
        h = str(window.location.hash or '')
    except Exception:
        h = ''
    if h.startswith('#batalhao'):
        render_batalhao_admin()
    elif h.startswith('#cia-1'):
        render_cia1()
    elif h.startswith('#cadastro-militar'):
        render_cadastro_militar()
    else:
        render_organogram_cards()

def render_organogram():
    svg = """
    <svg viewBox="0 0 960 520" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Organograma do 22º BPM">
      <defs>
        <linearGradient id="bpmGrad" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#8B5FBF" />
          <stop offset="60%" stop-color="#9966CC" />
          <stop offset="100%" stop-color="#A77AD9" />
        </linearGradient>
      </defs>

      <!-- Conectores -->
      <line x1="480" y1="170" x2="480" y2="240" stroke="#A27AD6" stroke-width="3" stroke-linecap="round" />
      <line x1="200" y1="240" x2="760" y2="240" stroke="#A27AD6" stroke-width="3" stroke-linecap="round" />
      <line x1="280" y1="240" x2="280" y2="300" stroke="#A27AD6" stroke-width="3" stroke-linecap="round" />
      <line x1="480" y1="240" x2="480" y2="300" stroke="#A27AD6" stroke-width="3" stroke-linecap="round" />
      <line x1="680" y1="240" x2="680" y2="300" stroke="#A27AD6" stroke-width="3" stroke-linecap="round" />

      <!-- Nó principal: 22º BPM (prédio) -->
      <g style="filter: drop-shadow(0 8px 18px rgba(17,24,39,0.12));">
        <rect x="360" y="60" rx="18" ry="18" width="240" height="110" fill="url(#bpmGrad)" />
        <!-- Ícone de prédio -->
        <g transform="translate(388,88)">
          <rect x="0" y="0" width="64" height="52" rx="6" ry="6" fill="rgba(255,255,255,0.18)" stroke="rgba(255,255,255,0.6)" stroke-width="1" />
          <g fill="#FFFFFF" opacity="0.85">
            <rect x="10" y="10" width="10" height="8" rx="1"/>
            <rect x="26" y="10" width="10" height="8" rx="1"/>
            <rect x="42" y="10" width="10" height="8" rx="1"/>
            <rect x="10" y="24" width="10" height="8" rx="1"/>
            <rect x="26" y="24" width="10" height="8" rx="1"/>
            <rect x="42" y="24" width="10" height="8" rx="1"/>
            <rect x="10" y="38" width="10" height="8" rx="1"/>
            <rect x="42" y="38" width="10" height="8" rx="1"/>
          </g>
        </g>
        <!-- Diamante sutil ao lado do título -->
        <g transform="translate(470,95)">
          <svg width="18" height="18" viewBox="0 0 24 24">
            <path d="M3 8l4-5h10l4 5-9 13L3 8z" stroke="#FFFFFF" stroke-width="1.5" fill="rgba(255,255,255,0.1)"/>
          </svg>
        </g>
        <text x="500" y="125" text-anchor="middle" style="font-weight:700; fill:#FFFFFF; font-size:20px;">22º BPM</text>
        <text x="500" y="145" text-anchor="middle" style="fill:#EDE9F7; font-size:12px; font-weight:600; opacity:.9;">Batalhão de Polícia Militar</text>
      </g>

      <!-- 1ª Companhia -->
      <g style="filter: drop-shadow(0 8px 18px rgba(17,24,39,0.12));">
        <rect x="200" y="300" rx="14" ry="14" width="160" height="90" fill="#FFFFFF" stroke="#C4B5E6" stroke-width="2" />
        <text x="280" y="342" text-anchor="middle" style="font-weight:700; fill:#111827; font-size:16px;">1ª Companhia</text>
        <text x="280" y="365" text-anchor="middle" style="fill:#4B5563; font-size:12px; font-weight:600;">Área Norte</text>
      </g>

      <!-- 2ª Companhia -->
      <g style="filter: drop-shadow(0 8px 18px rgba(17,24,39,0.12));">
        <rect x="400" y="300" rx="14" ry="14" width="160" height="90" fill="#FFFFFF" stroke="#C4B5E6" stroke-width="2" />
        <text x="480" y="342" text-anchor="middle" style="font-weight:700; fill:#111827; font-size:16px;">2ª Companhia</text>
        <text x="480" y="365" text-anchor="middle" style="fill:#4B5563; font-size:12px; font-weight:600;">Área Central</text>
      </g>

      <!-- 3ª Companhia -->
      <g style="filter: drop-shadow(0 8px 18px rgba(17,24,39,0.12));">
        <rect x="600" y="300" rx="14" ry="14" width="160" height="90" fill="#FFFFFF" stroke="#C4B5E6" stroke-width="2" />
        <text x="680" y="342" text-anchor="middle" style="font-weight:700; fill:#111827; font-size:16px;">3ª Companhia</text>
        <text x="680" y="365" text-anchor="middle" style="fill:#4B5563; font-size:12px; font-weight:600;">Área Sul</text>
      </g>
    </svg>
    """
    container = document.getElementById('org-container')
    if container:
        container.innerHTML = svg


def attach_handlers():
    btn_logout = document.getElementById('btn-logout')
    if btn_logout:
        btn_logout.addEventListener('click', handle_logout)

    nav_org = document.getElementById('nav-organograma')
    if nav_org:
        nav_org.addEventListener('click', handle_nav_organograma)

    nav_cad = document.getElementById('nav-cadastrar-militar')
    if nav_cad:
        nav_cad.addEventListener('click', handle_nav_cadastrar_militar)

    btn_toggle = document.getElementById('sidebar-toggle')
    if btn_toggle:
        btn_toggle.addEventListener('click', toggle_sidebar)


# Boot
ensure_login()
set_title()
attach_handlers()
try:
    window.addEventListener('hashchange', router)
except Exception:
    pass
router()
