from CollideObjectBase import SphereCollideObject
from panda3d.core import Loader, NodePath, Vec3
from direct.task.Task import TaskManager
from typing import Callable
from direct.task import Task
from SpaceJamClasses import Object
from panda3d.core import SamplerState

class Spaceship(SphereCollideObject):

    # Initialises Spaceship/Hero Class
    def __init__(self, loader: Loader, taskMgr: TaskManager, accept: Callable[[str, Callable], None], modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, Vec3(0,0,0), 1)

        self.taskManager = taskMgr
        self.accept = accept
        self.modelNode.setPos(posVec)
        self.modelNode.setScale(scaleVec)
        self.modelNode.setName(nodeName)

        tex = loader.loadTexture(texPath)
        tex.setMagfilter(SamplerState.FT_nearest)
        self.modelNode.setTexture(tex, 1)

        self.shipThrustSpeed = 5

        # Runs function to set player input keys
        self.setKeyBindings()

    def setKeyBindings(self):
        """ All of our keybindings for our ship's movement """

        # Forward movement
        self.accept('space', self.Thrust, [1])
        self.accept('space-up', self.Thrust, [0])

        self.accept('r', self.thrustRate, [1])
        self.accept('r-up', self.thrustRate, [0])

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

        trajectory = self.returnDown()

        self.modelNode.setFluidPos((self.modelNode.getPos() + trajectory * self.shipThrustSpeed))

        return Task.cont

    def thrustRate(self, keyDown):
        """ Adds tasks that change the ship speed """
        if keyDown:
            self.shipThrustSpeed = 20
        else:
            self.shipThrustSpeed = 5
    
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