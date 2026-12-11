"""draw.io diagrams for the methodology slides of the AT2 presentation (Assignment-02 deck).

Run from the project directory:
    .venv/bin/python Write_Ups/figures/make_slide_diagrams.py --png
Uses the Diagram helper from make_drawio_diagrams.py; colours follow the deck
(green 275317 = hotspots, blue 156082 = severity, orange C55A11 = evaluation highlight).
The Colab confusion matrix is embedded straight from Traffic_Incidents.ipynb.
"""
import base64
import json
from html import escape
from pathlib import Path

from make_drawio_diagrams import OUT, Diagram, export_png

ROOT = OUT.parent.parent
NAVY, GREEN, BLUE, ORANGE, GREY = '#0e2841', '#275317', '#156082', '#c55a11', '#7f7f7f'
LGREEN, LBLUE, LORANGE, LGREY = '#eef5ec', '#e6f0f4', '#fbe7d8', '#f2f2f2'


class SlideDiagram(Diagram):
    """White background (sits on a white slide) and support for embedded PNGs."""

    def image(self, png_bytes, x, y, w, h, parent='1'):
        cell = self._id()
        data = base64.b64encode(png_bytes).decode()
        style = f'shape=image;html=1;imageAspect=1;aspect=fixed;image=data:image/png,{data};'
        self.cells.append(f'<mxCell id="{cell}" value="" style="{style}" vertex="1" parent="{parent}">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return cell

    def save(self):
        path = super().save()
        path.write_text(path.read_text(encoding='utf-8').replace('background="#f6f8fa"', 'background="#ffffff"'),
                        encoding='utf-8')
        return path


def notebook_png(notebook, cell_index, output_index=0):
    nb = json.loads((ROOT / notebook).read_text(encoding='utf-8'))
    outputs = [o for o in nb['cells'][cell_index]['outputs'] if 'image/png' in o.get('data', {})]
    return base64.b64decode(outputs[output_index]['data']['image/png'])


def card(d, title, body, x, y, w, h, colour, fill, dashed=False, title_size=20, body_size=17, parent='1'):
    label = f'<b style="color:{colour};font-size:{title_size}px">{escape(title)}</b><br>{body}'
    return d.box(label, x, y, w, h, fill=fill, stroke=colour, font=body_size, dashed=dashed, parent=parent,
                 align='left', extra='spacingLeft=12;spacingRight=10;strokeWidth=2;')


# ---------------------------------------------------------------------------------------------
# Slide A · pilot → lesson → selected method
# ---------------------------------------------------------------------------------------------
def methods_flow():
    d = SlideDiagram('slide_methods_pilot_to_selected', 1400, 700)
    for label, x, w in [('PILOT · COLAB NOTEBOOK', 15, 360), ('WHAT THE PILOT SHOWED', 420, 400),
                        ('SELECTED METHOD', 865, 520)]:
        d.text(label, x, 0, w, 34, font=18, colour=GREY, bold=True)

    # Goal 1 lane
    g1 = d.lane('GOAL 1 · CRASH HOTSPOTS', 0, 40, 1400, 285, GREEN, LGREEN)
    a = card(d, 'K-Means', 'coordinates · hour · year', 15, 55, 360, 100, GREEN, '#ffffff', parent=g1)
    b = card(d, 'DBSCAN', 'density clusters, ranked by crash count', 15, 168, 360, 100, GREEN, '#ffffff', parent=g1)
    c = d.box('Grouped commute times and recording eras — <b>not places</b>', 420, 55, 400, 100, fill='#ffffff',
              stroke=GREY, font=18, parent=g1, extra='strokeWidth=1.5;')
    e = d.box('Busy roads always win; top sites <b>regress to the mean</b> next period', 420, 168, 400, 100,
              fill='#ffffff', stroke=GREY, font=18, parent=g1, extra='strokeWidth=1.5;')
    sel1 = d.box(f'<b style="font-size:21px;color:{GREEN}">Empirical-Bayes excess screening</b><br>'
                 'junctions and road links, no traffic volumes needed<br><br>'
                 '<span style="font-size:22px"><b>Shrunk excess = (O − E) × n / (n + k)</b></span><br><br>'
                 '<i>E</i> = serious crashes expected for the same year, site type, speed zone and remoteness<br>'
                 f'<span style="color:{GREY}">Comparators kept: count ranking, DBSCAN</span>',
                 865, 55, 520, 213, fill='#ffffff', stroke=GREEN, font=17, parent=g1,
                 extra='strokeWidth=3;spacingLeft=10;spacingRight=10;')
    for s, t in [(a, c), (b, e)]:
        d.edge(s, t, colour=GREEN, width=2.5)
    for s in (c, e):
        d.edge(s, sel1, colour=GREEN, width=2.5)

    # Goal 2 lane
    g2 = d.lane('GOAL 2 · SEVERE CRASH OUTCOMES', 0, 345, 1400, 285, BLUE, LBLUE)
    p = card(d, 'Random Forest + SMOTE', '5 severity classes<br>random train / test split<br>'
             'synthetic fatal crashes added', 15, 55, 360, 213, BLUE, '#ffffff', parent=g2)
    cm = d.image(notebook_png('Traffic_Incidents.ipynb', 48), 430, 81, 190, 160, parent=g2)
    d.text('Colab confusion matrix', 420, 243, 210, 30, font=14, colour=GREY, parent=g2)
    lesson = d.box('<b>42% accuracy</b><br>fatal recall <b>0 → 6%</b><br>SMOTE distorts probabilities<br>'
                   'random split mixes years', 650, 55, 170, 213, fill='#ffffff', stroke=GREY, font=16, parent=g2,
                   align='left', extra='strokeWidth=1.5;spacingLeft=8;')
    m1 = d.box(f'<b style="color:{BLUE}">Two yes/no targets</b>  serious (51%) · fatal (1.9%)', 865, 55, 520, 62,
               fill='#ffffff', stroke=BLUE, font=18, parent=g2, align='left',
               extra='strokeWidth=3;spacingLeft=12;')
    m2 = d.box(f'<b style="color:{BLUE}">Logistic regression</b>  interpretable baseline → odds ratios<br>'
               f'<b style="color:{BLUE}">Gradient boosting</b>  non-linear benchmark', 865, 130, 520, 72,
               fill='#ffffff', stroke=BLUE, font=18, parent=g2, align='left', extra='strokeWidth=3;spacingLeft=12;')
    m3 = d.box(f'<b style="color:{BLUE}">Permutation importance</b>  which inputs drive severity', 865, 214, 520, 54,
               fill='#ffffff', stroke=BLUE, font=18, parent=g2, align='left', extra='strokeWidth=3;spacingLeft=12;')
    d.edge(p, cm, colour=BLUE, width=2.5, entry=(0, 0.5))
    d.edge(cm, lesson, colour=BLUE, width=2.5, entry=(0, 0.5))
    for t in (m1, m2, m3):
        d.edge(lesson, t, colour=BLUE, width=2.5)

    # selection criteria
    d.text('<b>CHOSEN FOR</b>', 0, 645, 150, 50, font=18, colour=NAVY)
    for i, crit in enumerate(['Fit to the data', 'Explainable to engineers', 'Calibrated outputs',
                              'Robust to rare classes and drift', 'Cheap to rerun']):
        d.box(crit, 150 + i * 250, 645, 235, 50, fill=LORANGE, stroke=ORANGE, font=17, bold=True,
              font_colour=ORANGE, extra='strokeWidth=1.5;')
    return d.save()


# ---------------------------------------------------------------------------------------------
# Slide B · experimental design
# ---------------------------------------------------------------------------------------------
def x_of(year):
    """Compressed axis: 2001–2015 squeezed, then 92 px per year."""
    return 190 + (year - 2001) * 240 / 14 if year <= 2015 else 430 + (year - 2015) * 92


def experiments():
    d = SlideDiagram('slide_experimental_design', 1460, 720)
    d.text('WHICH YEARS ARE USED, AND WHY', 0, 0, 700, 30, font=18, colour=GREY, bold=True, align='left')
    for yr in (2001, 2015, 2020, 2023, 2024, 2025, 2026):
        d.text(str(yr) if yr < 2026 else '', x_of(yr) - 30, 32, 60, 22, font=15, colour=GREY)
    d.text('⋯', x_of(2008) - 20, 32, 40, 22, font=15, colour=GREY)

    rows = [('Severity label', 62, 62), ('Severity models', 140, 78), ('Hotspot sites', 234, 66)]
    for label, y, h in rows:
        d.text(f'<b>{label}</b>', 0, y, 180, h, font=17, colour=NAVY, align='right')

    def span(y0, y1, y, h, label, fill, stroke, colour='#ffffff', dashed=False, font=16):
        return d.box(label, x_of(y0), y, x_of(y1) - x_of(y0) - 4, h, fill=fill, stroke=stroke, font=font,
                     font_colour=colour, dashed=dashed, extra='strokeWidth=1.5;')

    span(2001, 2020, 62, 62, 'Recording drifts: hospitalised share <b>30.5% → 49.1%</b> · not used for fitting',
         LGREY, GREY, colour=NAVY, font=17)
    span(2020, 2025, 62, 62, '<b>Stable window 2020–2024</b>', GREEN, GREEN, font=18)
    span(2025, 2026, 62, 62, '2025<br>partial', '#ffffff', GREY, colour=GREY, dashed=True, font=14)

    span(2020, 2023, 140, 78, '<b>Train</b><br>38,644 crashes', BLUE, BLUE, font=17)
    span(2023, 2024, 140, 78, '<b>Validate</b><br>set alert<br>threshold', LBLUE, BLUE, colour=BLUE, font=14)
    span(2024, 2025, 140, 78, '<b>Test</b><br>scored<br>once', ORANGE, ORANGE, font=14)
    span(2025, 2026, 140, 78, 'reported<br>separately', '#ffffff', GREY, colour=GREY, dashed=True, font=13)

    span(2015, 2020, 234, 66, '<b>Rank sites</b> on 2015–2019', LGREEN, GREEN, colour=GREEN, font=17)
    span(2020, 2025, 234, 66, '<b>Measure the same sites</b> on 2020–2024', GREEN, GREEN, font=17)

    d.text('EXPERIMENTS · each changes one thing and is compared with a baseline', 0, 322, 1200, 30, font=18,
           colour=GREY, bold=True, align='left')
    cards = [
        ('Model comparison', 'Logistic vs boosting vs baseline<br>500 paired bootstraps',
         'Is the complex model worth it?', BLUE, LBLUE, False),
        ('Feature ablation', 'Remove unit counts, crash description; keep pre-crash inputs only',
         'Can severity be anticipated before a crash?', BLUE, LBLUE, False),
        ('Threshold and seeds', 'Recall targets 30–70%<br>five random seeds',
         'Is there a usable, stable alert point?', BLUE, LBLUE, False),
        ('Rule stability', 'Apriori on 2020–22 vs 2023–24',
         'Do the crash patterns recur?', NAVY, LGREY, False),
        ('Site persistence', 'Rank 2015–19, measure 2020–24<br>excess vs count ranking',
         'Do flagged sites stay bad?', GREEN, LGREEN, False),
        ('Site-list robustness', 'Vary snapping distance, minimum crashes, strata',
         'Do analyst choices change the list?', GREEN, LGREEN, False),
        ('Spatial hold-out', 'Hold out whole police districts',
         'Does it transfer to new areas?', GREY, '#ffffff', True),
        ('Rolling origin + exposure', 'Roll test year forward; add traffic volumes',
         'Does it hold over time and per km?', GREY, '#ffffff', True),
    ]
    w, h, gap = 350, 160, 20
    for i, (title, how, question, colour, fill, planned) in enumerate(cards):
        col, row = i % 4, i // 4
        body = f'{how}<br><i style="color:{NAVY}">{question}</i>'
        card(d, ('PLANNED · ' if planned else '') + title, body, col * (w + gap), 365 + row * (h + gap), w, h,
             colour, fill, dashed=planned, title_size=19, body_size=16)
    return d.save()


# ---------------------------------------------------------------------------------------------
# Slide C · evaluation questions → metrics → pilot results
# ---------------------------------------------------------------------------------------------
def metrics_panel():
    d = SlideDiagram('slide_evaluation_metrics', 600, 720)
    d.text('QUESTION → METRIC', 0, 0, 390, 30, font=16, colour=GREY, bold=True, align='left')
    d.text('PILOT RESULT', 400, 0, 200, 30, font=16, colour=GREY, bold=True)
    rows = [
        ('Does it find fatal crashes?', 'Average precision (+ ROC AUC)', '0.118', 'vs 0.019 random', BLUE),
        ('Are its probabilities honest?', 'Brier skill · reliability curve', '±0.04', 'from perfect calibration', BLUE),
        ('What would analysts face?', 'Precision and recall at a fixed threshold', '9 in 10',
         'alerts false at 50% recall', BLUE),
        ('Do flagged sites stay bad?', 'Later excess of the earlier top 100', '+45–50',
         'vs −3 when ranked by count', GREEN),
    ]
    y, h = 38, 128
    for q, metric, big, small, colour in rows:
        d.box(f'<b style="font-size:19px;color:{colour}">{q}</b><br>{metric}', 0, y, 385, h, fill='#ffffff',
              stroke=colour, font=17, align='left', extra='strokeWidth=2;spacingLeft=12;')
        d.box(f'<b style="font-size:34px;color:{colour}">{big}</b><br>{small}', 400, y, 200, h,
              fill=LBLUE if colour == BLUE else LGREEN, stroke=colour, font=15, extra='strokeWidth=2;')
        y += h + 14
    d.box(f'<b style="font-size:19px;color:{ORANGE}">Why not accuracy?</b><br>Always saying “not fatal” is '
          '<b>98% accurate</b> and finds no fatal crash', 0, y, 600, 720 - y, fill=LORANGE, stroke=ORANGE, font=17,
          align='left', extra='strokeWidth=2;spacingLeft=12;')
    return d.save()


# ---------------------------------------------------------------------------------------------
# Slide D · two data streams (why grouped data are analysed separately)
# ---------------------------------------------------------------------------------------------
def data_streams():
    d = SlideDiagram('slide_data_streams', 1400, 230)
    d.box('<b>STREAM A</b>', 0, 10, 140, 90, fill=BLUE, stroke=BLUE, font=18, font_colour='#ffffff')
    d.box('<b>STREAM B</b>', 0, 130, 140, 90, fill=GREEN, stroke=GREEN, font=18, font_colour='#ffffff')
    a = d.box(f'<b style="color:{BLUE}">One row per crash</b><br>crash locations · 415,407 crashes · road, time, vehicles',
              160, 10, 500, 90, fill=LBLUE, stroke=BLUE, font=17, extra='strokeWidth=2;')
    b = d.box(f'<b style="color:{GREEN}">Totals by year × police region</b><br>seatbelt and helmet use · driver '
              'demographics · speeding, drink driving, fatigue', 160, 130, 500, 90, fill=LGREEN, stroke=GREEN,
              font=17, extra='strokeWidth=2;')
    ma = d.box('Severity models · site screening · adjusted odds', 700, 10, 470, 90, fill='#ffffff', stroke=BLUE,
               font=18, bold=True, font_colour=BLUE, extra='strokeWidth=2;')
    mb = d.box('Rates per 100 casualties · matched odds within year and region', 700, 130, 470, 90,
               fill='#ffffff', stroke=GREEN, font=18, bold=True, font_colour=GREEN, extra='strokeWidth=2;')
    d.edge(a, ma, colour=BLUE, width=2.5)
    d.edge(b, mb, colour=GREEN, width=2.5)
    d.text(f'<b style="color:{ORANGE}">✕ no crash ID links them</b>', 160, 100, 500, 30, font=16)
    dash = d.box(f'<b style="color:{NAVY}">Planner dashboard</b><br>WHERE to look<br>+ WHY it is severe', 1210, 10,
                 190, 210, fill=LORANGE, stroke=ORANGE, font=17, extra='strokeWidth=2;')
    d.edge(ma, dash, colour=GREY, width=2)
    d.edge(mb, dash, colour=GREY, width=2)
    return d.save()


if __name__ == '__main__':
    import sys
    files = [methods_flow(), experiments(), metrics_panel(), data_streams()]
    for path in files:
        print('Wrote', path)
    if '--png' in sys.argv:
        for path in files:
            print('Exported', export_png(path))
