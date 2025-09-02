# Nexus - Sistema Integrado de Controle Funcional

Sistema desenvolvido para gerenciamento funcional de militares, com controle de acesso baseado em níveis de permissão.

## Como executar o projeto

1. **Abra o arquivo `index.html`**
   - Basta clicar duas vezes no arquivo `index.html` para abri-lo em seu navegador padrão.
   - Ou arraste o arquivo para uma janela do navegador aberta.

### Alternativa recomendada: servidor local

- Windows (duplo clique): `start_server.bat`
- PowerShell: `./start_server.ps1` (pode requerer: `Set-ExecutionPolicy -Scope Process Bypass -Force`)
- Manualmente: `python -m http.server 8000` e acesse `http://localhost:8000/`

O servidor abrirá automaticamente `login.html`. Deixe a janela do servidor aberta enquanto usa o sistema.

2. **Acesso**
   - A página de login será carregada automaticamente
   - Para testar, use qualquer login/senha (o sistema está em modo de demonstração)

## Funcionalidades Implementadas

- [x] Página de login responsiva
- [x] Validação de formulário
- [x] Feedback visual para o usuário
- [x] Toggle para mostrar/esconder senha
- [x] Animações suaves
- [x] Design moderno e limpo

## Próximos Passos

- [ ] Implementar autenticação real
- [ ] Criar dashboard administrativo
- [ ] Desenvolver módulo de gerenciamento de usuários
- [ ] Implementar controle de acesso baseado em funções (RBAC)

## Tecnologias Utilizadas

- HTML5
- CSS3 (com variáveis CSS)
- JavaScript (ES6+)
- React (via CDN)
- Framer Motion (para animações)
- Lucide Icons (para ícones)
- Tailwind CSS (via CDN para estilos utilitários)

## Suporte

Em caso de dúvidas ou problemas, entre em contato com a equipe de desenvolvimento.
