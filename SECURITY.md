# Segurança

Encontrou uma falha? Não abra uma issue pública. Use **Security → Report a vulnerability** neste repositório (aviso privado).

## O que o jogo faz para se proteger

- **Conta a partir da segunda missão.** Sem conta, o progresso fica só no navegador (`collie-dev:v1`) e nada de login é carregado. Com conta (Supabase, PKCE), cada pessoa só lê e grava a própria linha em `progresso_dev` (RLS).
- **Combinados só no aparelho** (`collie-dev:combinados`): o que a pessoa escreve para o AGENTS.md nunca é enviado, nem com conta.
- **O Python da pessoa roda em um worker**, no próprio navegador, com limite de 8 segundos. O Pyodide vem do jsDelivr em versão fixa.
- **Certificado conferido no servidor**: o código `CF-CLD-…` exige as 36 missões e o projeto final (mínimo 37).
- **Métricas anônimas**: só eventos, nunca o que a pessoa digita. Dá para desligar; Do Not Track e Global Privacy Control são respeitados.
- **Content Security Policy** em todas as páginas, sem script ou estilo inline.
- **Biblioteca de login versionada** e conferida por SHA-256 no CI.
- **CI só de leitura**, com o teste de segurança comum da Code Fauna.
