# Traincore

Aplicação de treino e nutrição, por João Victor da Silva. 

Demonstração: https://forma-training-three.vercel.app/

HTML, CSS, JavaScript, Vercel Functions. Dados locais; fichas anteriores e códigos FORMA1 permanecem compatíveis. IA educativa e ilustrações de referência licenciadas. Versão beta.


## Mídia e direitos de uso — versão atualizada

Todos os 55 exercícios têm ilustrações de referência do RepDB Free Tier; 53 têm posições inicial e final, e 15 têm também vídeos do Workout Free Videos. Algumas variantes ilustradas têm observação de equipamento. As sequências de duas imagens não são vídeos contínuos.

- **Exercise data by [RepDB (repdb.co)](https://repdb.co/)**. [Licença Free Tier v1.0](https://github.com/RepDB/exercise-dataset/blob/main/LICENSE-DATA.md): uso pessoal e comercial dentro de aplicativos, com atribuição visível; proibida redistribuição como dataset ou API e uso de imagens para derivação por IA. Não se usam amostras pagas. O aplicativo referencia apenas os arquivos necessários, sem copiar ou redistribuir o dataset. Versão de referência: `f12da458a90f353a86c953f204304d5a8bd98275`.
- [Workout Free Videos](https://github.com/namnq/workout-free-videos), versão v2.0.0: vídeos declarados CC0 1.0 Universal pelo mantenedor, com uso comercial permitido. Crédito preservado.
- Removidas as imagens e GIFs StrengthLog, fotografias Free Exercise DB de origem não confirmada, mídias do Free Exercise DB with Videos sem licença específica comprovada e prévias de terceiros. A busca externa de vídeos permanece como link, sem cópia nem incorporação automática de resultados.
- Arquivos e links personalizados permanecem locais, via IndexedDB; use somente materiais próprios ou autorizados. Não acompanham os códigos de compartilhamento ou backups JSON. Limites: 80 MB por vídeo e 12 MB por imagem.
- As mídias permanecem de seus titulares. O Traincore é gratuito, sem monetização planejada. As ilustrações são educativas e não substituem orientação profissional. Disponibilidade das fontes externas não é garantida.

## Acesso e finalidade

Projeto gratuito de acesso público via portfólio. Não há autorização geral de redistribuição do código ou de materiais de terceiros.

## Interface visual

A marca e as ilustrações decorativas de equipamento, planejamento, alimentação e registro de treino são construídas em SVG no próprio projeto, sem reutilizar imagens do RepDB como material de derivação. A interface usa Barlow Condensed e Manrope via Google Fonts, com alternativas do sistema. Fontes: [Barlow Condensed](https://github.com/google/fonts/tree/main/ofl/barlowcondensed) e [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope), distribuídas sob SIL Open Font License conforme os respectivos projetos. Os arquivos das fontes não são redistribuídos pelo repositório. As ilustrações dos exercícios continuam atribuídas às fontes descritas acima.


## Engineering evidence / Evidências de engenharia

[Architecture, decisions and bilingual walkthrough / Arquitetura, decisões e demonstração bilíngue](docs/engineering-quality.md).

Measured snapshot / Registro de 28/11/2026:

PT: Verificação estática e contêiner de interface aprovados; sem medição de cobertura em execução.

EN: Static checks and UI container passed; no runtime coverage measurement.

[Actual GitHub Actions run / Execução real de CI](https://github.com/JustJao1/traincore/actions/runs/46110693946).

[Portfolio evidence / Evidências no portfólio](https://justjao1.vercel.app/#engineering).

## Treino guiado

Abra uma ficha e escolha o dia em **Treino**. Selecione **Iniciar treino** para acompanhar a sessão uma etapa por vez: aquecimento geral, preparação específica, séries principais, descanso e cardio (quando previsto). O modo guiado reutiliza as marcações semanais, cargas e histórico existentes. O cronômetro respeita a opção de descanso automático da ficha. A opção Ver ficha completa permite sair sem apagar as marcações. Os dados continuam locais; mudar de navegador, dispositivo ou semana pode alterar o progresso disponível.

Verificação: `node tests/static.cjs`; o workflow Engineering quality também executa `tests/guided-browser.py` com dados sintéticos no contêiner local, em telas desktop e mobile. Não representa uma avaliação da execução física dos exercícios.
