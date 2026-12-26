# Channel Studio
Estúdio de produção para canais independentes. O [Channel Studio Plugin](plugins/channel-studio/README.md) inclui os pacotes no diretório instalado para que também funcionem fora deste repositório.

## Instalação no Claude Code após merge
```sh
claude plugin marketplace add DanielHABDias/DiazVerso-Plugin
claude plugin install channel-studio@channel-studio
```
Em instalação anterior registre origem e escopo, desative diazverso@diazverso e remova apenas o catálogo antigo diazverso após confirmar que não serve outros plugins. Refaça a adição e instalação acima no mesmo escopo. Reinicie a sessão e confira /channel-studio:setup e os agentes. Para reverter use checkout separado de bef5f31 como marketplace local, sem alterar projetos.

## Migração futura
Com autorização, renomear o mesmo repositório para Channel-Studio, atualizar repository no manifesto, remotes, instruções e fontes privadas. Testar acesso por SSH/HTTPS com conta autorizada e reinstalar o catálogo com nova origem conservando seu identificador. Não depender de redirecionamento. [Acervo](historico/README.md) fora do pacote.

## Produção
Para iniciar, escolher canal e objetivo, pesquisar, aprovar promessa e roteiro, produzir, revisar e entregar. Para retomar conferir última versão e aprovações, para Short usar shorts, para peça avulsa ir direto à skill. Exemplo de teste independente em programacao-ia — criar Short em inglês sobre um erro reproduzível, capa e descrição, conferir voz autorizada e ausência de mascote. Repetir em animacao com história original PT-BR e testar separadamente um post DiazVerso.

Lotes opcionais por canal e etapa. Durante o dia priorizar Roblox e deixar renders, transcrição e extração pesados para janela noturna autorizada. Separar saídas por ID e revisão, verificar espaço e energia, limitar concorrência, registrar falhas por item e retomar apenas incompletos. Nenhum agendamento instalado.

Para comparar fluxos use o mesmo prompt, vídeo, ativos, modelo, cache, fps e resolução. Isole ferramentas em sessões separadas. Registre tokens por modelo, chamadas, revisões, tempo humano e render local, tamanho, reabertura, legibilidade, ritmo, sincronia, variedade e aderência em avaliação cega. Uma amostra é indicativa.

## Reuso
Preservados scripts e licenças internos. Candidatos vistos no GitHub em dezembro de 2026 incluem [Watch](https://github.com/bradautomates/claude-video), [ÍRIS](https://github.com/HiveControlAgents/iris) e [Video Deconstructor](https://github.com/shivam098/video-deconstructor) com metadados MIT, [HyperFrames](https://github.com/heygen-com/hyperframes) Apache-2.0 e [skills Remotion](https://github.com/remotion-dev/skills) sem licença detectada na consulta. Preferir binários locais para amostragem simples. Nenhum pacote externo incorporado. Antes de adotar conferir versão, licença do artefato, manutenção, scripts de instalação, envio de mídia, integração Claude Code, custo e cobertura contra amostra conhecida.
