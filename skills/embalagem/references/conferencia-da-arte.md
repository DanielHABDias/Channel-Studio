# Conferência da arte por arquivo

## Briefing

`python3 scripts/validate_thumbnail_brief.py <brief.json>` confere completude, promessa, diferença entre A e B, assets e direitos declarados. Exemplo em `examples/thumbnail-brief.example.json`. Cada variante documenta `angle`, `visual_metaphor`, `layout`, `on_image_text`, `focus`, `contrast_plan`, `nox`, `assets_used` e `rationale`. Sem roteiro aprovado, o conceito é PRELIMINAR. Sem direitos, `PENDENTE DE DIREITOS`.

## Arquivo final

`python3 scripts/review_thumbnail.py <revisao.json> --root <pasta>` recebe `production_id`, `brief_id` e as variantes, cada uma com `path`, `sha256` do arquivo real, `drive_link`, `nox_used`, `reviewer` e seis `visual_checks` com estado e evidência: `mobile_text_legibility`, `promise_matches_script`, `focal_point`, `contrast_readability`, `brand_identity` e `nox_character_lock` (`NAO_APLICAVEL` só se o Nox não aparece).

Confere cabeçalho PNG ou JPEG, hash, 16:9 com pelo menos 1280×720 e a forma do link. **Não** faz OCR, não reconhece o Nox, não prova direitos nem abre o Drive. Antes de aprovar `titulo_thumbnail`, abrir as imagens em tamanho pequeno e reler o arquivo e o link. Sem arquivo real, `PENDENTE`.
