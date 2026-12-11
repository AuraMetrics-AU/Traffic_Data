"""Suggested risk assessment matrix for the AT2 report (Appendix: Project Risk Management).

Uses the report's own 5 × 5 scale (Department of Finance, n.d.) and plots the report's register risks
R01–R12 in their cells. Run from the project directory:
    .venv/bin/python Write_Ups/figures/make_report_risk_matrix.py --png
"""
from make_drawio_diagrams import export_png
from make_slide_diagrams import NAVY, GREY, SlideDiagram

RATING_FILL = {'Low': '#d9ead3', 'Medium': '#fff2b3', 'High': '#f9cb9c', 'Extreme': '#ea9999'}
RATING_TEXT = {'Low': '#38761d', 'Medium': '#7f6000', 'High': '#b45f06', 'Extreme': '#990000'}

LIKELIHOOD = [('Almost certain', '> 80% during the project'), ('Likely', '50–80%'), ('Possible', '25–50%'),
              ('Unlikely', '5–25%'), ('Rare', '< 5%')]
CONSEQUENCE = [('Insignificant', 'hours of rework'), ('Minor', 'days of rework or a caveat on one result'),
               ('Moderate', 'a milestone slips or a key result is revised'),
               ('Major', 'several results invalid, or users misled'),
               ('Severe', 'project failure, harm or legal breach')]
# Report Table B1, rows = likelihood (top = almost certain), columns = consequence
MATRIX = [['Medium', 'Medium', 'High', 'High', 'Extreme'],
          ['Medium', 'Medium', 'Medium', 'High', 'Extreme'],
          ['Low', 'Medium', 'Medium', 'High', 'High'],
          ['Low', 'Low', 'Medium', 'Medium', 'High'],
          ['Low', 'Low', 'Low', 'Medium', 'High']]
# Report Table B2 register: id → (likelihood, consequence)
REGISTER = {'R01': ('Likely', 'Major'), 'R02': ('Possible', 'Major'), 'R03': ('Possible', 'Major'),
            'R04': ('Possible', 'Moderate'), 'R05': ('Likely', 'Moderate'), 'R06': ('Possible', 'Major'),
            'R07': ('Possible', 'Moderate'), 'R08': ('Unlikely', 'Major'), 'R09': ('Possible', 'Moderate'),
            'R10': ('Almost certain', 'Major'), 'R12': ('Almost certain', 'Minor')}


def risk_matrix():
    d = SlideDiagram('report_risk_matrix', 1160, 830)
    left, top, cw, ch = 230, 175, 185, 115
    d.text('<b>Consequence →</b>', left, 0, 5 * cw, 34, font=26, colour=NAVY)
    for j, (name, desc) in enumerate(CONSEQUENCE):
        d.text(f'<b>{name}</b><br><span style="font-size:19px;color:{GREY}">{desc}</span>', left + j * cw, 40,
               cw, 125, font=24, colour=NAVY)
    d.text('<b>Likelihood ↓</b>', 0, top - 42, left - 14, 34, font=26, colour=NAVY, align='right')
    names = [n for n, _ in CONSEQUENCE]
    for i, (lname, ldesc) in enumerate(LIKELIHOOD):
        y = top + i * ch
        d.text(f'<b>{lname}</b><br><span style="font-size:19px;color:{GREY}">{ldesc}</span>', 0, y, left - 14, ch,
               font=24, colour=NAVY, align='right')
        for j, rating in enumerate(MATRIX[i]):
            ids = [r for r, (lk, cq) in REGISTER.items() if lk == lname and cq == names[j]]
            label = (f'<span style="font-size:20px;color:{RATING_TEXT[rating]}">{rating}</span><br>'
                     + (f'<b style="font-size:27px">{" · ".join(ids)}</b>' if ids else ''))
            d.box(label, left + j * cw, y, cw, ch, fill=RATING_FILL[rating], stroke='#ffffff', font=18,
                  rounded=False, font_colour=NAVY, extra='strokeWidth=3;')
    legend_y = top + 5 * ch + 22
    for k, rating in enumerate(['Low', 'Medium', 'High', 'Extreme']):
        d.box(rating, left + k * 150, legend_y, 138, 42, fill=RATING_FILL[rating], stroke=RATING_FILL[rating],
              font=20, bold=True, font_colour=RATING_TEXT[rating])
    d.text('IDs: project risk register', left + 610, legend_y, 320, 42, font=19, colour=GREY, align='left')
    return d.save()


if __name__ == '__main__':
    import sys
    path = risk_matrix()
    print('Wrote', path)
    if '--png' in sys.argv:
        print('Exported', export_png(path))
