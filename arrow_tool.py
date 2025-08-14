from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QAction
import os


class ArrowTool:

    def __init__(self,iface):
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)


    def initGui(self):
        self.action = QAction(QIcon(self.plugin_dir+'/img/arrow.png'),"Arrow-Tool")
        self.action.setObjectName("Arrow-Tool")
        self.action.setWhatsThis("A Tool to calculate the shortest Line as arrow between two features")
        self.action.triggered.connect(self.run)


        self.iface.addPluginToMenu("Arrow-Tool", self.action)
        #Toolbar
        self.toolbar = self.iface.addToolBar("Arrow-Tool")
        self.toolbar.setObjectName("Arrow-Tool")
        self.toolbar.addAction(self.action)
    
    def unload(self):
        self.iface.removePluginVectorMenu("Arrow-Tool",self.action)



    def run(self):
        pass



    

