from direct.showbase.ShowBase import ShowBase
from direct.showbase.Loader import Loader
from direct.task import Task
from panda3d.core import SamplerState
from panda3d.core import Vec3
from panda3d.core import NodePath

from panda3d.core import *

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

class Drone(Object):

    droneCount = 0

    # Initialises Drone Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):
        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class Planet(Object):

    # Initialises Planet Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class Universe(Object):

    # Initialises Universe Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class SpaceStation(Object):

    # Initialises Space Station Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class Spaceship(Object):

    # Initialises Spaceship/Hero Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

        self.taskManager = Task.TaskManager()

    def setKeyBindings(self):
        """ All of our keybindings for our ship's movement """

        # Forward movement
        self.accept('space', self.Thrust, [1])
        self.accept('space-up', self.Thrust, [0])

        # Left-Right turning
        self.accept('a', self.leftTurn, [1])
        self.accept('a-up', self.leftTurn, [0])
        self.accept('d', self.rightTurn, [1])
        self.accept('d-up', self.rightTurn, [0])

        # Left-Right rotation
        self.accept('q', self.leftRot, [1])
        self.accept('q-up', self.leftRot, [0])
        self.accept('e', self.rightRot, [1])
        self.accept('e-up', self.rightRot, [0])

        # Up-Down turning
        self.accept('w', self.upTurn, [1])
        self.accept('w-up', self.upTurn, [0])
        self.accept('s', self.downTurn, [1])
        self.accept('s-up', self.downTurn, [0])

    def Thrust(self, keyDown):
        """ Adds tasks that moves the ship forward """
        if keyDown:
            self.taskManager.add(self.ApplyThrust, "forward-thrust")
        else:
            self.taskManager.remove("forward-thrust")

    def ApplyThrust(self, task):
        """ Moves the ship forward """
        rate = 5

        trajectory = self.returnDown()

        self.modelNode.setFluidPos((self.modelNode.getPos() + trajectory * rate))

        return Task.cont

    def leftTurn(self, keyDown):
        """ Adds tasks that turn the ship left """
        if keyDown:
            self.taskManager.add(self.applyLeftTurn, 'left-turn')
        else:
            self.taskManager.remove('left-turn')

    def applyLeftTurn(self, keyDown):
        """ Turns the ship left """
        rate = .5
        self.modelNode.setR(self.modelNode, rate)
        return Task.cont

    def rightTurn(self, keyDown):
        """ Adds tasks that turn the ship right """
        if keyDown:
            self.taskManager.add(self.applyRightTurn, 'right-turn')
        else:
            self.taskManager.remove('right-turn')

    def applyRightTurn(self, keyDown):
        """ Turns the ship right """
        rate = -.5
        self.modelNode.setR(self.modelNode, rate)
        return Task.cont

    # Functions for getting the ship's relative vectors
    def returnForward(self):
        ut = self.modelNode.getParent().getRelativeVector(self.modelNode, Vec3.forward())
        ut.normalize()
        return ut
    def returnBackward(self):
        dt = self.modelNode.getParent().getRelativeVector(self.modelNode, Vec3.backward())
        dt.normalize()
        return dt
    def returnUp(self):
        ut = self.modelNode.getParent().getRelativeVector(self.modelNode, Vec3.up())
        ut.normalize()
        return ut
    def returnDown(self):
        dt = self.modelNode.getParent().getRelativeVector(self.modelNode, Vec3.down())
        dt.normalize()
        return dt
    def returnLeft(self):
        lt = self.modelNode.getParent().getRelativeVector(self.modelNode, Vec3.left())
        lt.normalize()
        return lt
    def returnRight(self):
        rt = self.modelNode.getParent().getRelativeVector(self.modelNode, Vec3.right())
        rt.normalize()
        return rt

    def upTurn(self, keyDown):
        """ Adds tasks that turn the ship up """
        if keyDown:
            self.taskManager.add(self.applyUpTurn, 'up-turn')
        else:
            self.taskManager.remove('up-turn')

    def applyUpTurn(self, keyDown):
        """ Turns the ship upward """
        rate = .5
        self.modelNode.setP(self.modelNode, rate)
        return Task.cont

    def downTurn(self, keyDown):
        """ Adds tasks that turn the ship down """
        if keyDown:
            self.taskManager.add(self.applyDownTurn, 'down-turn')
        else:
            self.taskManager.remove('down-turn')

    def applyDownTurn(self, keyDown):
        """ Turns the ship downward """
        rate = -.5
        self.modelNode.setP(self.modelNode, rate)
        return Task.cont 
    
    def leftRot(self, keyDown):
        """ Adds tasks that rotate the ship left """
        if keyDown:
            self.taskManager.add(self.applyLeftRot, 'left-Rot')
        else:
            self.taskManager.remove('left-Rot')

    def applyLeftRot(self, keyDown):
        """ Rotates the ship left """
        rate = .5
        self.modelNode.setH(self.modelNode, rate)
        return Task.cont

    def rightRot(self, keyDown):
        """ Adds tasks that rotate the ship right """
        if keyDown:
            self.taskManager.add(self.applyRightRot, 'right-Rot')
        else:
            self.taskManager.remove('right-Rot')

    def applyRightRot(self, keyDown):
        """ Rotates the ship right """
        rate = -.5
        self.modelNode.setH(self.modelNode, rate)
        return Task.cont