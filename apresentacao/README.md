# Apresentação do RotaClima

Apresentação de 10 slides, em português, que explica o RotaClima para o NASA Space Apps Challenge 2026 (desafio "Field Shift: Adapting Farms with NASA Data"). Ela usa fotos reais de uso livre e capturas de tela do site [rotaclima10.streamlit.app](https://rotaclima10.streamlit.app/).

## Arquivos

| Arquivo | Para que serve |
|---|---|
| `RotaClima_apresentacao.pdf` | Apresentar ou enviar |
| `RotaClima_apresentacao.pptx` | Abrir no PowerPoint (cada slide é uma imagem, sem texto editável) |
| `RotaClima_apresentacao.html` | Abrir no navegador; as setas do teclado passam os slides |
| `fonte/` | Código que gera a apresentação |

## Slides

1. Capa
2. O desafio
3. Nossa solução
4. Tecnologia e dados da NASA
5. Como funciona o site (4 passos)
6. Por dentro do cálculo
7. Exemplo: Talhão 1 em Rio Verde (GO)
8. Testes de estresse (pior safra e clima de 2050)
9. Clima da fazenda
10. Por que importa

Os números do exemplo vêm da fazenda demonstrativa do site. Talhões, solo e preços são fictícios; o clima da NASA é real.

## Como editar e gerar de novo

- Textos e layout: `fonte/slides.html`, `fonte/style.css` e `fonte/photo.css`.
- Gerar o HTML: `python3 fonte/build.py`. Ele embute fontes e imagens num único arquivo.
- Gerar as imagens dos slides: `python3 fonte/render.py 2`. Requer Playwright e Chrome com CDP em `localhost:29229`.
- PDF: imprimir o HTML no Chrome (o CSS já define páginas de 1280 × 720 px).
- Capturas de tela do site: `fonte/capturas.py`.

## Créditos das imagens

Lista completa, com licença, autor e link, em `fonte/img/credits.json`.

- Capa: lavouras em Perdizes (MG), vistas da ISS. NASA, domínio público.
- Seca no Brasil (satélite): NASA Earth Observatory, domínio público.
- Satélite SMAP: NASA/JPL, domínio público.
- Lavouras vistas do espaço (Sentinel-2): ESA/Copernicus, CC BY-SA 3.0 IGO.
- Solo rachado: o_andras, CC BY-SA 4.0.
- Soja em Brasnorte (MT): Marcelo Camargo/Agência Brasil, CC BY 3.0 BR.
- Colheita de soja: Roosevelt Pinheiro/ABr, CC BY 3.0 BR.
- Milho: Carlos Ebert, CC BY 2.0.
- Sorgo: Steffen Bauer (saatpilot.de), CC BY 4.0.
- Solo saudável: USDA NRCS, domínio público.
- Capturas de tela: site RotaClima.

## Vídeo

`video/RotaClima_video.mp4`: vídeo de 2min32s, em Full HD, mostrando o site em uso (fazenda de exemplo de Rio Verde, GO), com narração em português em voz sintetizada (Microsoft Edge TTS, voz pt-BR-FranciscaNeural). O texto da narração está em `video/roteiro.md`.

Para gerar de novo (em `video/fonte/`): `tts.py` cria os áudios a partir de `narr.json`, `record.py` grava a tela do site (Playwright + ffmpeg x11grab) e `edit.py` corta os trechos e junta com a narração.
