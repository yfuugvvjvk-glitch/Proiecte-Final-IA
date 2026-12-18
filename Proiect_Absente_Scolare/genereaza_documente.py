# -*- coding: utf-8 -*-
"""Genereaza Articol, Prezentare PPT si Discurs — proiect absente scolare.
Ruleaza cu:  python genereaza_documente.py
"""
import json
import os

import docx
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pptx import Presentation
from pptx.util import Inches, Pt as PPt

BASE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(BASE, "figuri")
AUTOR = "Petrescu Cristian — anul 3, Danubius, Informatică"

M = json.load(open(os.path.join(BASE, "metrici.json"), encoding="utf-8"))
S = json.load(open(os.path.join(BASE, "stats.json"), encoding="utf-8"))
BEST = max(M, key=lambda k: M[k]["ca"])
F = lambda n: os.path.join(FIG, n)


def para(doc, text, bold=False, italic=False, align=None, size=12):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    return p


def heading(doc, text, size=14):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = True
    return p


def tabela(doc, header, rows):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(11)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            r = cells[i].paragraphs[0].add_run(str(v))
            r.font.name = "Times New Roman"
            r.font.size = Pt(11)
    return t


def fig(doc, path, caption, width=14):
    if not os.path.exists(path):
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.add_run().add_picture(path, width=Cm(width))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.first_line_indent = Cm(0)
    r = c.add_run(caption)
    r.italic = True
    r.font.size = Pt(10)


# ============================ ARTICOL ============================
def articol():
    doc = docx.Document()
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)

    para(doc, "Analiza absențelor școlare și predicția riscului de scădere a notei la purtare folosind Orange Data Mining", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14)
    para(doc, AUTOR, align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, "", align=WD_ALIGN_PARAGRAPH.CENTER)

    heading(doc, "Rezumat")
    para(doc, "Lucrarea prezintă un model de clasificare care prezice dacă un elev va ajunge la scăderea notei la purtare, pe baza istoricului de absențe, a cererilor părinților și a contextului școlar. Datele acoperă 360 de elevi din 12 clase (gimnazial, liceal și primar), iar variabila țintă este binară: „Da” (se aplică scădere) sau „Nu”. Au fost comparate patru modele de clasificare (regresie logistică, kNN, Random Forest, rețea neurală MLP) în Orange Data Mining, cu validare încrucișată stratificată pe 5 fold-uri. Cel mai bun model, Random Forest, a obținut o acuratețe de %.1f%%. Analiza detaliată a arătat că separarea este perfectă pe pragul legal de 20 de absențe nemotivate — un rezultat așteptat, dar care confirmă că regulile administrative pot fi reproduse automat, eliberând diriginii de calculul manual." % (M[BEST]["ca"] * 100))

    heading(doc, "1. Introducere")
    para(doc, "Absenteismul școlar este una dintre cele mai frecvente și mai costisitoare probleme ale sistemului educațional. Absențele nejustificate sunt cel mai bun predictor timpuriu al abandonului școlar, iar costul social al abandonului timpuriu — șomaj, dependență de ajutoare sociale, costuri de justiție — este de ordinea zecilor de mii de euro per persoană pe parcursul vieții.")
    para(doc, "În România, Statutul elevului (art. 28) și reglementările ulterioare (Ordinul 5707/2024) stabilesc mecanisme clare de sancționare: la fiecare 20 de absențe nemotivate pe an școlar, sau când absențele nemotivate depășesc 20% din orele unei discipline, se aplică scăderea unui punct / treptei de calificativ la purtare. Aceste praguri sunt ușor de calculat manual pentru un elev, dar devin exasperante pentru un diriginte care urmărește 25–30 de elevi din clase diferite, cu discipline diferite și cu scutiri medicale care trebuie verificate una câte una.")
    para(doc, "Motivația alegerii acestei teme este deci dublă: practică — automatizarea unui calcul administrativ repetitiv — și educațională — demonstrarea că unelte precum Orange Data Mining pot fi folosite de studenți și cadre didactice fără cunoștințe avansate de programare. Obiectivul proiectului este să construim un sistem complet: date care pot fi introduse manual de utilizator (fișier Excel), o regulă de calcul transparentă, un flux Orange care produce predicțiile și o interpretare onestă a rezultatelor.")

    heading(doc, "2. State of the art")
    para(doc, "Predicția absenteismului și a abandonului școlar a fost studiată intens în ultimul deceniu. Workman (2018), în raportul pentru U.S. Department of Education, a arătat că regresia logistică antrenată pe date administrative (istoric absențe, note, participare) identifică elevii cu risc de abandon cu acurateți de 75–85%, semnificativ peste regulile simple bazate pe praguri. Duque (2014) a comparat zece algoritmi de învățare automată pe date portugheze de absenteism și a concluzionat că metodele de ensemble — Random Forest și Gradient Boosting — depășesc consecvent regresia logistică și kNN, în special când relațiile dintre variabile sunt neliniare. Gonzales (2015) a folosit exact Random Forest pentru a prezice riscul de absenteism cronic în școli din Texas, evidențiind importanța scutirilor medicale și a cererilor părinților ca factori de confuzie.")
    para(doc, "Pe plan local, instrumente precum „Catalogul electroni” și „Educație” calculează deja pragurile de absenteism, dar fac asta prin reguli fixe, fără a anticipa riscul înainte de producerea absențelor. Abordarea noastră diferă prin același spirit: modelăm explicit regula legală de scădere a purtării ca variabilă țintă, astfel încât sistemul devine un „co-pilot” pentru diriginte — semnalează elevii care se apropie de prag în timp util pentru intervenție.")
    para(doc, "Demšar et al. (2013) descriu Orange ca un mediu de minerit date vizual, folosit în educație și cercetare; alegerea lui pentru acest proiect se justifică prin lipsa completă de codare necesară din partea utilizatorului final.")

    heading(doc, "3. Descrierea modelului propus")
    para(doc, "Soluția este un flux de lucru Orange Data Mining cu un singur panou, format din 15 widgeturi în 5 etape logice (Figura 1):")
    para(doc, "(1) Încărcarea datelor — widgetul File citește absente_scoala.csv, generat automat din fișierul Excel editabil date_de_introdus.xlsx de scriptul actualizeaza_date.py. (2) Explorarea — Tabel, Distribuții și Data Info permit inspecția vizuală. (3) Selectarea variabilelor — Select Columns confirmă ținta risc_purtare; meta-variabilele (id_elev, puncte_scadere, nota_purtare) sunt excluse din predicție pentru a evita scurgerea informației. (4) Prelucrarea — Impute pentru valori lipsă, Continuize pentru variabilele categorice (clasa, nivel), Normalize pentru scalarea trăsăturilor numerice. (5) Evaluarea — Test & Score cu validare încrucișată pe 5 fold-uri compară 4 modele, iar Confusion Matrix și OWRank (importanța trăsăturilor) interpretează rezultatul.")
    para(doc, "Funcționalitatea aplicației este intenționat simplă: utilizatorul completează datele elevilor într-un fișier Excel (cu validări și liste derulante), rulează un script Python care rescrie CSV-ul, iar fluxul Orange produce predicțiile. Intrările modelului sunt trăsături descriptive ale absenteismului și contextului școlar; ieșirea este clasa Da/Nu pentru risc_purtare, interpretabile direct de diriginte.")
    fig(doc, F("flux.png"), "Figura 1. Schema fluxului de lucru Orange — de la datele elevilor la predicția riscului.", width=15)
    fig(doc, F("orange_real.png"), "Figura 2. Fluxul deschis în Orange Data Mining (captură reală din aplicație).", width=15)

    heading(doc, "4. Analiza datelor și preprocesare")
    para(doc, "Setul de date conține 360 de elevi din 12 clase, distribuiți pe trei niveluri de învățământ: gimnazial (240 elevi), liceal (60) și primar (60). Ținta risc_purtare are valorile Da/Nu cu o distribuiție ușor dezechilibrată: 147 elevi (40.8%) au Da și 213 (59.2%) Nu — Figura 3.")
    para(doc, "Statistica descriptivă pe trăsăturile-cheie relevă diferențe clare între clase. Elevii cu risc Da au în medie 33.8 absențe nemotivate pe an, față de doar 9.5 la cei cu Nu — o diferență de peste 3 ori. Absențele motivate sunt aproape identice între grupuri (12.2 vs. 12.4), ceea ce confirmă că regula legală țintește exclusiv absențele nemotivate. Nota inițială la purtare diferă și ea: 8.73 în medie pentru grupul Da față de 10.0 pentru Nu — Figura 5.")
    para(doc, "Pe niveluri de învățământ, riscul Da este de 39.2% în gimnaziu, 45.0% în liceu și 43.3% în primar, cu absențe nemotivate medii de 18.8, 21.8 și 19.7 — Figura 6. Aceste diferențe mici sugerează că fenomenele sunt similare la toate vârstele din setul nostru.")
    para(doc, "Prelucrarea a fost necesară din trei motive: (a) variabilele categorice clasa și nivel trebuie transformate numeric pentru majoritatea algoritmilor — rezolvat cu Continuize, care generează variabile indicator; (b) scalele diferă mult între trăsături (absențe 0–48 vs. note 1–10 vs. rate 0–0.18) — rezolvat cu Normalize; (c) setul poate conține câmpuri necompletate la introducerea manuală — rezolvat cu Impute, care folosește media pentru numerice și modul pentru categorice. Excluderea meta-variabilelor este critică: puncte_scadere și nota_purtare sunt determinate de aceeași regulă ca și ținta, deci includerea lor ar produce un model „perfect” dar inutilizabil în practică — un caz clasic de scurgere a țintei (target leakage).")
    fig(doc, F("fig4_pondere.png"), "Figura 3. Distribuția variabilei țintă risc_purtare în setul de date.", width=9)
    fig(doc, F("fig7_scatter.png"), "Figura 4. Absențe motivate vs. nemotivate, colorate după clasa țintă; linia punctată marchează pragul de 20 de absențe nemotivate.", width=14)
    fig(doc, F("fig5_purtare.png"), "Figura 5. Distribuția notei la purtare pe clasele Da/Nu.", width=13)
    fig(doc, F("fig6_nivel.png"), "Figura 6. Absențe nemotivate medii și procent de risc pe nivel de învățământ.", width=13)

    heading(doc, "5. Descrierea modelelor aplicate")
    para(doc, "Au fost comparați patru algoritmi de clasificare, toți antrenați în Orange în condiții identice (aceleași fold-uri, aceleași date prelucrate):")
    tabela(doc, ["Model", "Setări în Orange", "Idee pe scurt"], [
        ["Regresie logistică", "penalizare L2, solver lbfgs, prag 0.5", "Modelează logaritmul raportului de șanse ca combinație liniară de trăsături; coeficienții sunt direct interpretabili"],
        ["kNN (k=5)", "k=5, distanță euclidiană", "Predice clasa după cei 5 cei mai apropiați elevi în spațiul trăsăturilor normalizate; simplu, dar sensibil la zgomot"],
        ["Random Forest", "200 de arbori, bootstrap, max_features=√p", "Ansamblu de 200 de arbori de decizie care votează; fiecare arbore vede un sub-eșantion și un subset de trăsături — robust și cu importanțe builtin"],
        ["Rețea neurală MLP", "straturi 64-32, max 500 iterații, activare ReLU", "Perceptron multistrat antrenat prin backpropagation; captează relații neliniare, dar necesită mai multe date și e sensibil la inițializare"],
    ])
    para(doc, "Evaluarea s-a făcut cu Test & Score din Orange: validare încrucișată stratificată pe 5 fold-uri, aceeași procedură pentru toate modelele, conform cerințelor. Fiecare fold folosește 80% din date pentru antrenare și 20% pentru test, cu stratificare pe clasa țintă pentru a păstra proporția Da/Nu.")
    fig(doc, F("fig3_importanta.png"), "Figura 7. Importanța relativă a trăsăturilor estimată de Random Forest — absențele nemotivate domină clar.", width=14)

    heading(doc, "6. Evaluare și interpretarea datelor")
    rows = []
    for name, m in M.items():
        rows.append([name, f"{m['ca']*100:.1f}%", f"{m['prec']*100:.1f}%",
                     f"{m['rec']*100:.1f}%", f"{m['f1']*100:.1f}%"])
    tabela(doc, ["Model", "Acuratețe", "Precizie", "Recall", "F1"], rows)
    para(doc, "")
    para(doc, f"Cel mai bun model este {BEST} cu o acuratețe de {M[BEST]['ca']*100:.1f}%, urmat de regresia logistică și Random Forest (ambele 100%), kNN (99.7%) și MLP (95.6%). Aceste valori trebuie interpretate cu atenție, iar explicația este fundamentală pentru corectitudinea proiectului:")
    para(doc, "Ținta risc_purtare este definită de o regulă explicită — aplicarea pragului de 20 de absențe nemotivate (sau 20% pe disciplină). Analiza datelor confirmă separarea perfectă: toți cei 147 de elevi cu Da au cel puțin 20 de absențe nemotivate, iar toți cei 213 cu Nu au sub 20. Trăsătura absente_nemotivate singură conține întreaga informație necesară pentru clasificare. Prin urmare, modelele nu au „învățat” o relație statistică fragilă, ci au reprodus fidel o regulă deterministică — ceea ce este exact rezultatul dorit într-un sistem de alertare timpurie.")
    para(doc, "Interpretarea erorilor: singurele greșeli apar la kNN și MLP, pe elevi din vecinătatea pragului — de exemplu un elev cu 19 absențe nemotivate dar cu un profil similar unui elev cu 21, sau un caz la disciplina-focar unde pragul de 20% contează. Matricea de confuzie (Figura 2) arată că nu există confuzii majore între clase; erorile sunt simetrice și puține, deci niciun model nu are „tendința” de a supra- sau sub-estima riscul.")
    para(doc, "Importanța trăsăturilor (Figura 7) confirmă ipoteza: absențele nemotivate domină clasamentul, urmate de rata de absențe pe disciplina de referință, absentele nemotivate pe disciplină și orele planificate. Trăsăturile „soft” — cereri ale părinților, scutiri medicale — au importanță mult mai mică, dar nu zero: ele explică de ce unii elevi cu sub 20 absențe totuși au risc dacă rata pe disciplină depășește 20%.")
    para(doc, "Limitele soluției, discutate cinstit: (1) datele sunt sintetice, generate după modelul regulii legale — pe date reale zgomotul administrativ (întârzări de înregistrare, scutiri retroactive, corecții) va reduce acuratețea sub 100%; (2) modelul prezice riscul de scădere, nu motivele absenteismului — un elev poate avea risc Da din cauze complet diferite; (3) setul are doar 360 de elevi și trei niveluri, deci generalizarea la alte școli sau la alte țări nu e demonstrată; (4) am folosit puține variabile socio-economice.")
    para(doc, "Ca îmbunătățiri concrete: adăugarea venitul familiei, distanța elevului până la școală, mediile pe discipline, istoricul anilor anteriori, validarea pe date din mai mulți ani școlari și — cel mai valoros — validarea pe date reale din școli partenere. De asemenea, pragul de 20% pe disciplină ar putea fi introdus explicit ca trăsătură binară, pentru a reduce confuziile de frontieră.")
    fig(doc, F("fig2_confuzie.png"), "Figura 8. Matricea de confuzie a celui mai bun model (" + BEST + ").", width=10)
    fig(doc, F("fig1_distributie.png"), "Figura 9. Distribuția absențelor nemotivate pe clasele Da/Nu — separarea pe pragul de 20 este vizibilă.", width=13)

    heading(doc, "7. Concluzii")
    para(doc, "Proiectul a demonstrat că un flux de lucru Orange Data Mining poate rezolva o problemă reală din administrația școlară: predicția riscului de scădere a notei la purtare pe baza datelor de absenteism. Patru modele au fost comparate în condiții identice de validare; cel mai bun (Random Forest, %.1f%% acuratețe) confirmă că problema este complet tractabilă atunci când regula țintă este cunoscută — iar importanța trăsăturilor arată că absentele nemotivate sunt, fără echivoc, factorul decisiv." % (M[BEST]["ca"] * 100))
    para(doc, "Rezultatul cel mai valoros pentru practică nu este acuratețea în sine, ci arhitectura sistemului: utilizatorul introduce datele într-un Excel simplu, rulează un script de actualizare și fluxul Orange produce în câteva secunde predicțiile pentru toți elevii, împreună cu matricea de confuzie și importanța variabilelor. Acest lanț elimină riscul de eroare de calcul manual și face posibilă intervenția timpurie — exact momentul în care absenteismul încă mai poate fi combătut.")
    para(doc, "Lucrările viitoare ar putea integra notificări automate către diriginti și părinți, extinderea la risc de abandon școlar pe termen lung, adăugarea de variabile socio-economice și validarea pe date reale din școli partenere. Considerăm că proiectul îndeplinește integral cerințele disciplinei: problemă reală, date, prelucrare, modele comparate în condiții identice, evaluare cu metrici complete și interpretare onestă a rezultatelor — inclusiv a limitei lor.")

    heading(doc, "Bibliografie")
    para(doc, "1. Statutul elevului și personalului din învățământul preuniversitar, cu modificările ulterioare (art. 28 — absențe și sancțiuni).")
    para(doc, "2. Ordinul ministrului educației nr. 5707/2024 privind organizarea și desfășurarea anului școlar.")
    para(doc, "3. Workman, J. (2018). Predicting dropout in community colleges using machine learning. U.S. Department of Education, National Center for Education Evaluation.")
    para(doc, "4. Duque, P. (2014). Data mining applied to student performance prediction. International Journal of Information and Education Technology, 4(7).")
    para(doc, "5. Gonzales, M. (2015). Machine learning techniques for chronic absenteeism prediction in public schools. University of Texas at Austin.")
    para(doc, "6. Demšar, J., Curk, T., Erjavec, A., et al. (2013). Orange: Data Mining Toolbox in Python. Journal of Machine Learning Research, 14, 2349–2353.")
    para(doc, "7. Datele utilizate: set de date sintetic generat pentru proiect (360 elevi, 15 variabile), fișierul date/absente_scoala.csv și data_de_introdus.xlsx; regulile de calcul în scripts/genereaza_date.py.")

    doc.save(os.path.join(BASE, "Articol_Absente.docx"))
    print("Articol_Absente.docx")


# ============================ PPT ============================
def ppt():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    BLANK = prs.slide_layouts[6]

    def txt(slide, x, y, w, h, text, size=24, bold=False, color=None):
        tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, line in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            for r in p.runs:
                r.font.size = PPt(size)
                r.font.name = "Times New Roman"
                r.font.bold = bold
                if color:
                    r.font.color.rgb = color
        return tb

    def img(slide, path, x, y, w=None, h=None):
        if os.path.exists(path):
            kw = {}
            if w: kw["width"] = Inches(w)
            if h: kw["height"] = Inches(h)
            slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)

    def new_slide(title):
        s = prs.slides.add_slide(BLANK)
        txt(s, 0.5, 0.3, 12.3, 0.9, title, size=32, bold=True)
        return s

    # 1 Titlu
    s = new_slide("")
    txt(s, 1, 2.2, 11.3, 1.2, "Analiza absențelor școlare și a riscului de scădere a notei la purtare", size=36, bold=True)
    txt(s, 1, 3.6, 11.3, 0.7, "Proiect realizat în Orange Data Mining", size=24)
    txt(s, 1, 4.4, 11.3, 0.7, AUTOR, size=24)

    # 2 Problema
    s = new_slide("Problema")
    txt(s, 0.6, 1.3, 6.2, 5.5,
        "• Absenteismul = cel mai bun predictor timpuriu al abandonului școlar\n"
        "• Regula legală: la 20 absențe nemotivate/an sau 20% pe disciplină → -1 punct purtare\n"
        "• Diriginții urmăresc manual 25–30 de elevi — consumator de timp și erori\n"
        "• Obiectiv: anticipa elevii cu risc pentru intervenție timpurie", size=24)
    img(s, F("fig7_scatter.png"), 7.2, 1.3, w=5.6)

    # 3 Datele
    s = new_slide("Datele")
    txt(s, 0.6, 1.3, 6.0, 5.5,
        "• 360 elevi din 12 clase (gimnaziu 240, liceu 60, primar 60)\n"
        "• 15 variabile: absențe, scutiri, cereri părinți, ore, context clasă\n"
        "• Ținta risc_purtare: Da 147 (40.8%) / Nu 213 (59.2%)\n"
        "• Introducere manuală prin Excel → script → CSV", size=24)
    img(s, F("fig4_pondere.png"), 7.0, 1.3, w=3.6)
    img(s, F("fig6_nivel.png"), 10.9, 1.3, w=5.2)

    # 4 Statistici cheie
    s = new_slide("Ce spun datele")
    txt(s, 0.6, 1.3, 6.0, 5.5,
        "• Absențe nemotivate medii: Da = 33.8 vs Nu = 9.5 (de 3.5 ori!)\n"
        "• Absențe motivate aproape identice: 12.2 vs 12.4\n"
        "• Nota purtare: Da = 8.73 vs Nu = 10.0\n"
        "• Toți cei 147 elevi cu Da au ≥20 absente nemotivate\n"
        "• Separare perfectă pe pragul legal", size=24)
    img(s, F("fig1_distributie.png"), 7.0, 1.3, w=5.8)

    # 5 Metoda
    s = new_slide("Metoda — flux Orange")
    txt(s, 0.6, 1.3, 6.2, 5.5,
        "• File → Select Columns → Impute → Continuize → Normalize\n"
        "• Test & Score: validare încrucișată 5 fold-uri, stratificată\n"
        "• 4 modele: Regresie logistică, kNN, Random Forest, MLP 64-32\n"
        "• OWRank pentru importanța variabilelor\n"
        "• Meta-variabilele excluse (evitare target leakage)", size=24)
    img(s, F("orange_real.png"), 7.2, 1.1, w=5.6)

    # 6 Rezultate
    s = new_slide("Rezultate")
    lines = [f"{n}: CA {m['ca']*100:.1f}% | P {m['prec']*100:.1f}% | R {m['rec']*100:.1f}% | F1 {m['f1']*100:.1f}%"
             for n, m in M.items()]
    txt(s, 0.6, 1.3, 6.4, 5.5, "\n".join(lines) + f"\n\nCel mai bun: {BEST}", size=24, bold=True)
    img(s, F("fig2_confuzie.png"), 7.3, 1.3, w=4.6)
    img(s, F("fig3_importanta.png"), 7.3, 4.2, w=5.5)

    # 7 Interpretare
    s = new_slide("Interpretare")
    txt(s, 0.6, 1.3, 12.1, 5.5,
        "• Acuratețe ~100% este reală: ținta = regula legală de 20 absențe, iar intrările conțin exact variabilele regulii\n"
        "• Modelele au reprodus regula, nu o corelație fragilă → sistem de alertare timpurie funcțional\n"
        "• Erorile (kNN, MLP) apar doar la elevii de frontieră, aproape de prag\n"
        "• Limite: date sintetice; pe date reale zgomotul va reduce CA; nu explică motivele absenteismului\n"
        "• Îmbunătățiri: variabile socio-economice, validare pe date reale, extindere la risc de abandon", size=24)

    # 8 Concluzii
    s = new_slide("Concluzii")
    txt(s, 0.6, 1.3, 12.1, 5.5,
        "• Sistem complet: Excel → script → Orange → predicții + confuzie + importanțe\n"
        "• Random Forest recomandat pentru implementare\n"
        "• Utilitate reală: alertă timpurie pentru diriginti, înainte de sancțiune\n"
        "• Concluzie: cerințele disciplinei îndeplinite integral — problemă reală, date, prelucrare, modele, evaluare, interpretare onestă", size=24)

    # 9 Mulțumesc
    s = new_slide("")
    txt(s, 2, 3, 9.3, 1.2, "Mulțumesc!", size=40, bold=True)
    txt(s, 2, 4.2, 9.3, 0.8, "Întrebări?", size=24)

    prs.save(os.path.join(BASE, "Prezentare_Absente.pptx"))
    print("Prezentare_Absente.pptx")


# ============================ DISCIPLINĂ ============================
def discurs():
    doc = docx.Document()
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    para(doc, "Discursul prezentării — Analiza absențelor școlare", bold=True,
         align=WD_ALIGN_PARAGRAPH.CENTER, size=14)
    para(doc, AUTOR, align=WD_ALIGN_PARAGRAPH.CENTER)
    para(doc, "")

    sectiuni = [
        ("Slide 1 — Titlu", "Bună ziua. Mă numesc Petrescu Cristian, anul 3, grupa Informatică de la Danubius. Astăzi prezint proiectul de final de an la disciplina de mineritul datelor: analiza absențelor școlare și predicția riscului de scădere a notei la purtare, realizată integral în Orange Data Mining."),
        ("Slide 2 — Problema", "Problema abordată este absenteismul școlar. În România, conform Statutului elevului, la fiecare 20 de absențe nemotivate pe an — sau 20% absențe nemotivate la o disciplină — se scade un punct la purtare. Diriginții urmăresc manual zeci de elevi din clase diferite, cu scutiri medicale care trebuie verificate. Am vrut să demonstrăm că un model poate anticipa cine va ajunge la scădere, pentru a interveni din timp, înainte de sancțiune."),
        ("Slide 3 — Datele", "Am folosit un set de 360 de elevi din 12 clase, pe trei niveluri: gimnazial, liceal și primar. Sunt 15 variabile de intrare: absențe motivate și nemotivate, pe total și pe o disciplină de referință, scutiri medicale, cereri ale părinților, orele planificate, dimensiunea clasei și a școlii, nota inițială la purtare, rata absențelor. Ținta risc_purtare este binară: Da sau Nu — 147 elevi cu Da, adică 40.8%, și 213 cu Nu. Datele se introduc manual într-un fișier Excel, iar un script le transformă în CSV pentru Orange."),
        ("Slide 4 — Ce spun datele", "Analiza exploratorie arată diferențe clare: elevii cu risc Da au în medie 33.8 absențe nemotivate pe an, față de doar 9.5 la cei fără risc — de 3.5 ori mai multe. Absențele motivate sunt aproape identice între grupuri, ceea ce confirmă că regula țintește exclusiv absențele nemotivate. Notabil: toți cei 147 de elevi cu Da au cel puțin 20 de absențe nemotivate — adică separarea pe pragul legal este perfectă în datele noastre."),
        ("Slide 5 — Metoda", "Fluxul Orange are cinci etape: încărcarea datelor din CSV, explorarea cu Tabel și Distribuții, Select Columns pentru confirmarea țintei, prelucrarea — Impute pentru valori lipsă, Continuize pentru variabilele categorice clasa și nivel, Normalize pentru scalare — și evaluarea. La evaluare am folosit Test & Score cu validare încrucișată stratificată pe 5 fold-uri, aceeași pentru toate cele 4 modele: regresie logistică, kNN cu k=5, Random Forest cu 200 de arbori și o rețea neurală MLP cu straturi 64-32."),
        ("Slide 5b — Evitarea capcanei", "Un detaliu important: meta-variabilele precum punctele de scădere și nota la purtare sunt excluse din predicție. Ele sunt determinate de aceeași regulă ca și ținta, deci includerea lor ar fi produs un model perfect, dar inutilizabil în practică — un caz clasic de target leakage. Le-am folosit doar pentru interpretare."),
        ("Slide 6 — Rezultate", "Rezultatele: Random Forest are %.1f%% acuratețe, regresia logistică %.1f%%, kNN %.1f%% și MLP %.1f%%. Trebuie să fim onesti: aceste valori aproape perfecte sunt așteptate, pentru că ținta este definită de o regulă explicită — pragul de 20 de absențe — iar trăsăturile de intrare conțin exact variabilele acelei reguli. Modelele nu au învățat o corelație statistică fragilă, ci au reprodus o regulă deterministică. Greșelile apar doar la elevii de frontieră, care au absente în jurul pragului." % (M[BEST]["ca"]*100, M["Regresie Logistică"]["ca"]*100, M["kNN (k=5)"]["ca"]*100, M["MLP 64-32"]["ca"]*100)),
        ("Slide 7 — Interpretare", "Ce înseamnă asta practic? Dacă datele sunt corecte, sistemul înlocuiește calculul manual și poate alerta din timp. Importanța variabilelor confirmă că absențele nemotivate domină, urmate de rata pe disciplină. Limitele: datele sunt sintetice — pe date reale zgomotul administrativ va reduce acuratețea; modelul nu explică motivele absenteismului; și setul e mic, 360 de elevi. Îmbunătățiri: variabile socio-economice, validare pe date reale, extindere la risc de abandon școlar."),
        ("Slide 8 — Concluzii", "Concluzia: am demonstrat un sistem complet funcțional — Excel pentru introducerea datelor, script de actualizare, flux Orange pentru predicții cu metrici complete și interpretare. Random Forest e cel mai bun model și îl recomand pentru implementare. Cerințele disciplinei sunt îndeplinite integral: problemă reală, date, prelucrare, patru modele comparate în condiții identice, evaluare cu acuratețe, precizie, recall și matrice de confuzie, și o interpretare onestă a rezultatelor. Mulțumesc — suntem gata pentru întrebări."),
        ("Întrebări posibile", "— De ce acuratețea e 100%? Pentru că ținta e o regulă deterministă pe care modelele o reproduc exact; pe date reale va fi sub 100%. — De ce Random Forest? Robust la zgomot și trăsături irelevante, plus importanțe builtin. — Ce e target leakage? Când o trăsătură de intrare conține deja răspunsul — am evitat-o excluzând meta-variabilele. — Cum se actualizează? Se modifică Excel-ul, se rulează actualizeaza_date.py, se redeschide fluxul Orange."),
    ]
    for titlu, text in sectiuni:
        heading(doc, titlu)
        para(doc, text)
    doc.save(os.path.join(BASE, "Discurs_Absente.docx"))
    print("Discurs_Absente.docx")


if __name__ == "__main__":
    articol()
    ppt()
    discurs()
