#!/usr/bin/env python3
"""Добавляет BPMNDI к atm-withdrawal.bpmn.

Семантическая модель лежит в atm-withdrawal.bpmn, координаты — ниже.
Скрипт идемпотентен: если BPMNDiagram уже есть, он заменяет его
на тот же набор (совпадает с отрендеренным atm-withdrawal.svg).
"""

from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "atm-withdrawal.bpmn"
PLANE = "Process_Descriptive_ATM"

# id: (x, y, width, height)  — взяты из текущего DI файла
SHAPES: dict[str, tuple[int, int, int, int]] = {
    "Start_1":              (150, 280, 36, 36),
    "Gw_Nfc":               (250, 273, 50, 50),
    "Gw_NfcWork":           (250, 380, 50, 50),
    "Task_InsertCard":      (360, 255, 120, 80),
    "Task_TapCard":         (360, 365, 120, 80),
    "Boundary_Timeout":     (402, 237, 36, 36),
    "End_Timeout":          (500, 132, 36, 36),
    "Task_Pin":             (540, 255, 120, 80),
    "Task_CheckPin":        (720, 255, 120, 80),
    "Gw_PinOk":             (890, 270, 50, 50),
    "Gw_Attempts":          (890, 380, 50, 50),
    "End_Block":            (1000, 392, 36, 36),
    "Task_Amount":          (1000, 255, 120, 80),
    "Task_CheckFunds":      (1180, 255, 120, 80),
    "Gw_FundsOk":           (1350, 270, 50, 50),
    "Task_ReturnCard_Fail": (1300, 380, 140, 80),   # ← НОВАЯ
    "End_FundsFail":        (1480, 402, 36, 36),    # ← сдвинут правее
    "Task_TakeCard":        (1460, 255, 120, 80),
    "Timer_Wait":           (1632, 277, 36, 36),
    "Task_TakeMoney":       (1720, 255, 120, 80),
    "End_Success":          (1902, 277, 36, 36),
}

# id: [(x, y), ...]
EDGES: dict[str, list[tuple[int, int]]] = {
    "Flow_To_GwNfc":     [(186, 298), (250, 298)],
    "Flow_HasNfc":       [(275, 323), (275, 380)],
    "Flow_NoNfc":        [(300, 298), (360, 295)],
    "Flow_NfcOk":        [(300, 405), (360, 405)],
    "Flow_NfcBroken":    [(285, 390), (349, 296), (360, 296)],
    "Flow_Timeout":      [(438, 255), (480, 255), (480, 150), (500, 150)],
    "Flow_To_Pin":       [(480, 295), (540, 295)],
    "Flow_TapToPin":     [(480, 405), (480, 295), (540, 295)],
    "Flow_RetryPin":     [(890, 405), (600, 405), (600, 335)],
    "Flow_PinEntered":   [(660, 295), (720, 295)],
    "Flow_PinChecked":   [(840, 295), (890, 295)],
    "Flow_PinNo":        [(915, 320), (915, 380)],
    "Flow_PinYes":       [(940, 295), (1000, 295)],
    "Flow_Block":        [(940, 405), (1000, 410)],
    "Flow_AmountChosen": [(1120, 295), (1180, 295)],
    "Flow_FundsChecked": [(1300, 295), (1350, 295)],
    "Flow_FundsNo":      [(1375, 320), (1375, 360), (1370, 360), (1370, 380)],  # ← теперь в Task_ReturnCard_Fail
    "Flow_FundsFailEnd": [(1440, 420), (1440, 460), (1480, 460), (1480, 420)],  # ← НОВАЯ связь
    "Flow_FundsYes":     [(1400, 295), (1460, 295)],
    "Flow_CardTaken":    [(1580, 295), (1632, 295)],
    "Flow_WaitDone":     [(1668, 295), (1720, 295)],
    "Flow_MoneyTaken":   [(1840, 295), (1902, 295)],
}


def shape_xml(element_id: str) -> str:
    x, y, w, h = SHAPES[element_id]
    return (
        f'    <bpmndi:BPMNShape id="{element_id}_di" bpmnElement="{element_id}">\n'
        f'      <dc:Bounds x="{x}" y="{y}" width="{w}" height="{h}" />\n'
        "    </bpmndi:BPMNShape>"
    )


def edge_xml(element_id: str) -> str:
    lines = [f'    <bpmndi:BPMNEdge id="{element_id}_di" bpmnElement="{element_id}">']
    for x, y in EDGES[element_id]:
        lines.append(f'      <di:waypoint x="{x}" y="{y}" />')
    lines.append("    </bpmndi:BPMNEdge>")
    return "\n".join(lines)


def main() -> None:
    xml = SOURCE.read_text(encoding="utf-8")
    # вырезаем старый DI (если есть)
    xml = re.sub(
        r"\n  <bpmndi:BPMNDiagram.*?</bpmndi:BPMNDiagram>",
        "",
        xml,
        flags=re.S,
    )
    diagram = [
        '  <bpmndi:BPMNDiagram id="BPMNDiagram_1">',
        f'    <bpmndi:BPMNPlane id="BPMNPlane_1" bpmnElement="{PLANE}">',
    ]
    diagram += [shape_xml(e) for e in SHAPES]
    diagram += [edge_xml(e) for e in EDGES]
    diagram += ["    </bpmndi:BPMNPlane>", "  </bpmndi:BPMNDiagram>"]
    xml = xml.replace("</bpmn:definitions>", "\n".join(diagram) + "\n</bpmn:definitions>")
    SOURCE.write_text(xml, encoding="utf-8")
    print(f"DI добавлен: {len(SHAPES)} фигур, {len(EDGES)} связей")


if __name__ == "__main__":
    main()