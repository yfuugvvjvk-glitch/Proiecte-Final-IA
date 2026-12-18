"""Generează UN SINGUR flux Orange pentru proiectul de absențe școlare."""
import os
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from AnyQt.QtWidgets import QApplication
app = QApplication.instance() or QApplication([])

from orangewidget.utils.filedialogs import RecentPath
from orangecanvas.scheme import readwrite
from Orange.widgets.data.owfile import OWFile
from Orange.widgets.model.owrandomforest import OWRandomForest
from Orange.widgets.model.owneuralnetwork import OWNNLearner

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "fluxuri_orange")
os.makedirs(OUT, exist_ok=True)

W = {
    "file": "Orange.widgets.data.owfile.OWFile",
    "table": "Orange.widgets.data.owtable.OWTable",
    "dist": "Orange.widgets.visualize.owdistributions.OWDistributions",
    "info": "Orange.widgets.data.owdatainfo.OWDataInfo",
    "select": "Orange.widgets.data.owselectcolumns.OWSelectAttributes",
    "impute": "Orange.widgets.data.owimpute.OWImpute",
    "continuize": "Orange.widgets.data.owcontinuize.OWContinuize",
    "preprocess": "Orange.widgets.data.owpreprocess.OWPreprocess",
    "rank": "Orange.widgets.data.owrank.OWRank",
    "test": "Orange.widgets.evaluate.owtestandscore.OWTestAndScore",
    "cm": "Orange.widgets.evaluate.owconfusionmatrix.OWConfusionMatrix",
    "logreg": "Orange.widgets.model.owlogisticregression.OWLogisticRegression",
    "knn": "Orange.widgets.model.owknn.OWKNNLearner",
    "rf": "Orange.widgets.model.owrandomforest.OWRandomForest",
    "nn": "Orange.widgets.model.owneuralnetwork.OWNNLearner",
}


def pack(widget):
    return readwrite.dumps(widget.settingsHandler.pack_data(widget), format="pickle")[0].strip()


w = OWFile()
w.recent_paths = [RecentPath(
    abspath=os.path.join(ROOT, "date", "absente_scoala.csv"),
    prefix="", relpath="", title="Absente școlare", sheet="", file_format=None)]
FILE_SET = pack(w)

rf = OWRandomForest()
rf.n_estimators = 200
rf.use_random_state = True
RF_SET = pack(rf)

nn = OWNNLearner()
nn.hidden_layers_input = "64, 32,"
nn.max_iterations = 3000
nn.auto_apply = True
nn.replicable = True
NN_SET = pack(nn)


class Scheme:
    def __init__(self, title, desc):
        self.title, self.desc = title, desc
        self.nodes, self.links, self.props = [], [], {}

    def node(self, nid, key, title, pos):
        self.nodes.append((nid, key, title, pos))

    def link(self, lid, src, dst, sch="Data", dch="Data", sid="data", did="data"):
        self.links.append((lid, src, dst, sch, dch, sid, did))

    def prop(self, nid, text, fmt="pickle"):
        self.props[nid] = (fmt, text)

    def save(self, path):
        root = ET.Element("scheme", {"version": "2.0", "title": self.title,
                                     "description": self.desc})
        nodes = ET.SubElement(root, "nodes")
        for nid, key, title, pos in self.nodes:
            qn = W[key]
            ET.SubElement(nodes, "node", {
                "id": str(nid), "name": qn.split(".")[-2], "qualified_name": qn,
                "project_name": "Orange3", "version": "", "title": title,
                "position": pos})
        links = ET.SubElement(root, "links")
        for lid, src, dst, sch, dch, sid, did in self.links:
            ET.SubElement(links, "link", {
                "id": str(lid), "source_node_id": str(src), "sink_node_id": str(dst),
                "source_channel": sch, "sink_channel": dch, "enabled": "true",
                "source_channel_id": sid, "sink_channel_id": did})
        ET.SubElement(root, "annotations")
        ET.SubElement(root, "thumbnail")
        nprops = ET.SubElement(root, "node_properties")
        for nid, (fmt, text) in self.props.items():
            p = ET.SubElement(nprops, "properties", {"node_id": str(nid), "format": fmt})
            p.text = text
        ET.SubElement(root, "session_state")
        ET.indent(ET.ElementTree(root), space="\t")
        ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)


s = Scheme(
    "Absențe școlare - risc de scădere la purtare",
    "Flux unic. Datele demo sunt deja încărcate. Modifică datele în Excel, rulează ACTUALIZEAZA_DATE.bat, apoi apasă Apply în Test & Score.")

s.node(0, "file", "1. Date elevi (360 rânduri)", "(40, 60)")
s.node(1, "table", "2. Tabelul de date", "(280, 40)")
s.node(2, "dist", "3. Distribuția riscului", "(280, 200)")
s.node(3, "info", "4. Informații despre date", "(280, 350)")
s.node(4, "select", "5. Alege variabilele și ținta", "(500, 60)")
s.node(5, "impute", "6. Completează valorile lipsă", "(700, 60)")
s.node(6, "continuize", "7. Transformă variabilele categorice", "(900, 60)")
s.node(7, "preprocess", "8. Normalizează datele", "(1100, 60)")
s.node(8, "rank", "9. Importanța variabilelor", "(1100, 230)")
s.node(9, "test", "10. Test & Score (5 fold-uri)", "(1450, 60)")
s.node(10, "logreg", "Logistic Regression", "(1240, -70)")
s.node(11, "knn", "kNN (k=5)", "(1240, 20)")
s.node(12, "rf", "Random Forest (200 arbori)", "(1240, 110)")
s.node(13, "nn", "Neural Network MLP 64-32", "(1240, 200)")
s.node(14, "cm", "11. Matricea de confuzie", "(1700, 60)")

for lid, src, dst in [(0, 0, 1), (1, 0, 2), (2, 0, 3), (3, 0, 4),
                      (4, 4, 5), (5, 5, 6), (6, 6, 7)]:
    s.link(lid, src, dst)
s.link(7, 4, 8, "Data", "Data", "data", "data")
s.link(8, 7, 9, "Preprocessed Data", "Data", "preprocessed_data", "train_data")
for i, nid in enumerate([10, 11, 12, 13]):
    s.link(9 + i, nid, 9, "Learner", "Learner", "learner", "learner")
s.link(13, 9, 14, "Evaluation Results", "Evaluation Results",
       "evaluations_results", "evaluation_results")

s.prop(0, FILE_SET)
s.prop(12, RF_SET)
s.prop(13, NN_SET)

path = os.path.join(OUT, "ABSENTE_SCOLARE.ows")
s.save(path)
print("Generat:", path)
