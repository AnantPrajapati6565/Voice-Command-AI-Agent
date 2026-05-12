# main.py
import threading
from kernel        import VoiceKernel
from gui.dashboard import Dashboard

kernel    = VoiceKernel()
dashboard = Dashboard(kernel=kernel)

t = threading.Thread(
    target=kernel.run,
    args=(dashboard,),
    daemon=True
)
t.start()

dashboard.run()







# py -3.11 main.py