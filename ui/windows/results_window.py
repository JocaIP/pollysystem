from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel


class ResultsWindow(QDialog):
    def __init__(self, poll, results: dict, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f'Resultados — {poll.titulo}')
        self.setMinimumSize(560, 360)
        layout = QVBoxLayout()

        # try to render a bar chart if matplotlib is available
        try:
            from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
            from matplotlib.figure import Figure

            fig = Figure(figsize=(6, 4))
            canvas = FigureCanvas(fig)
            ax = fig.subplots()
            labels = [o.texto for o in poll.opcoes]
            counts = [results.get(o.id, 0) for o in poll.opcoes]
            ax.bar(labels, counts, color='#2b82ff')
            ax.set_ylabel('Votos')
            ax.set_xlabel('Opções')
            ax.set_title(poll.titulo)
            fig.tight_layout()
            layout.addWidget(canvas)
        except Exception:
            # fallback: textual representation
            txt = f"Resultados (opcao_id -> votos):\n{results}\n\nOpções:\n"
            for o in poll.opcoes:
                txt += f"{o.id} — {o.texto}\n"
            lbl = QLabel(txt)
            lbl.setWordWrap(True)
            layout.addWidget(lbl)

        self.setLayout(layout)
