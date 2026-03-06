from direct.showbase.ShowBase import ShowBase
from direct.showbase.Loader import Loader
from direct.task import Task
from panda3d.core import SamplerState
from panda3d.core import Vec3
from panda3d.core import NodePath

from panda3d.core import *

from CollideObjectBase import *

class Object(ShowBase):

    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
                texPath: str, posVec: Vec3, scaleVec: float, rotVec = (0, 0, 0)):

        # Creates object and gives it a model.
        self.modelNode = loader.loadModel(modelPath)
        # Adds object to renderer
        self.modelNode.reparentTo(parentNode)
        # Sets Object Position
        self.modelNode.setPos(posVec)
        # Sets Object Rotation (Optional)
        self.modelNode.setHpr(rotVec)
        # Sets Object Scale
        self.modelNode.setScale(scaleVec)
        # Set Node Name
        self.modelNode.setName(nodeName)

        # Loads texture from Assets folder
        tex = loader.loadTexture(texPath)
        # Disables texture filtering (for that low-res look!)
        tex.setMagfilter(SamplerState.FT_nearest)
        # Sets object Texture to objTex
        self.modelNode.setTexture(tex, 1)

class Drone(SphereCollideObject):

    droneCount = 0

    # Initialises Drone Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super(Drone, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 3.5)
        
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        tex.setMagfilter(SamplerState.FT_nearest)
        self.modelNode.setTexture(tex, 1)


class Planet(SphereCollideObject):

    # Initialises Planet Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super(Planet, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 1.1)
        
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        tex.setMagfilter(SamplerState.FT_nearest)
        self.modelNode.setTexture(tex, 1)

class Universe(InverseSphereCollideObject):

    # Initialises Universe Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):
        super(Universe, self).__init__(loader, modelPath, parentNode, nodeName, Vec3(0, 0, 0), 0.9)
        
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        tex.setMagfilter(SamplerState.FT_nearest)
        self.modelNode.setTexture(tex, 1)

class SpaceStation(CapsuleCollidableObject):

    # Initialises Space Station Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super(SpaceStation, self).__init__(loader, modelPath, parentNode, nodeName, 
                                           1, -1, 5, 1, -1, -5, 10)

        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        tex.setMagfilter(SamplerState.FT_nearest)
        self.modelNode.setTexture(tex, 1)
