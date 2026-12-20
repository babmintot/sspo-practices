# ССПО — практики 1–3

Сценарий: снятие наличных в банкомате.

| Что | Где |
| --- | --- |
| BPMN-процесс | `bpmn/atm-withdrawal.bpmn` (Camunda Modeler или bpmn.io) |
| Картинка BPMN | `bpmn/atm-withdrawal.png` / `.svg` |
| Диаграмма последовательности | `uml/sequence-withdrawal.puml` + `.png` / `.svg` |
| UseCase-диаграмма | `uml/usecase-atm.puml` + `.png` / `.svg` |
| Диаграмма API | `api/api-bankomat.puml` + `.png` / `.svg` |
| Описание API | `api/API_Bankomat.md` |
| Отчёт | `Отчёт — ССПО, практики 1-3.docx` / `.pdf` |
| Всё одним архивом | `ССПО — практики 1-3.zip` |

## Как открыть
- **BPMN:** Camunda Modeler или https://demo.bpmn.io/ — `bpmn/atm-withdrawal.bpmn`
- **UML / API:** PlantUML или https://www.plantuml.com/plantuml/uml/ — вставить `.puml`
- **Отчёт:** PDF/DOCX в корне; всё также внутри zip

## Пересборка
```bash
# BPMN: координаты и PNG/SVG
cd bpmn && python3 add-di.py
# UML + API
cd ../uml && plantuml -tpng *.puml && plantuml -tsvg *.puml
cd ../api && plantuml -tpng *.puml && plantuml -tsvg *.puml
# Отчёт
python build_report.py
libreoffice --headless --convert-to pdf "Отчёт — ССПО, практики 1-3.docx"
