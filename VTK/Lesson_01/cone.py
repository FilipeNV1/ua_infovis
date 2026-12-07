###############################################################################
#       						Cone.py
###############################################################################

# This example creates a polygonal model of a Cone e visualize the results in a
# VTK render window.
# The program creates the cone, rotates it 360º and closes
# The pipeline  source -> mapper -> actor -> renderer  is typical 
# and can be found in most VTK programs

# Imports

# Import all VTK modules
from vtkmodules.all import *

# Import only needed modules
# import vtkmodules.vtkInteractionStyle
# import vtkmodules.vtkRenderingOpenGL2
# from vtkmodules.vtkFiltersSources import vtkConeSource
# from vtkmodules.vtkRenderingCore import (
#     vtkActor,
#     vtkPolyDataMapper,
#     vtkRenderWindow,
#     vtkRenderWindowInteractor,
#     vtkRenderer
# )

def main():

    # We Create an instance of vtkConeSource and set some of its
    # properties. The instance of vtkConeSource "cone" is part of a
    # visualization pipeline (it is a source process object); it produces data
    # (output type is vtkPolyData) which other filters may process.
    
    #coneSource = vtkSphereSource() # task 1: change from vtkConeSource() to vtkSphereSource()
    #coneSource = vtkCylinderSource() # task 2: change from vtkSphereSource() to vtkCylinderSource()
    coneSource = vtkConeSource()
    sphereSource = vtkSphereSource()
    # We create an instance of vtkPolyDataMapper to map the polygonal data
    # into graphics primitives. We connect the output of the cone source 
    # to the input of this mapper.
  
    coneMapper = vtkPolyDataMapper()
    coneMapper.SetInputConnection( coneSource.GetOutputPort() )
    sphereMapper = vtkPolyDataMapper()
    sphereMapper.SetInputConnection( sphereSource.GetOutputPort() )

    # We create an actor to represent the cone. The actor orchestrates rendering
    # of the mapper's graphics primitives. An actor also refers to properties
    # via a vtkProperty instance, and includes an internal transformation
    # matrix. We set this actor's mapper to be coneMapper which we created
    # above.
  
    coneActor = vtkActor()
    coneActor.GetProperty().SetColor(0.2, 0.63, 0.79)
    coneActor.SetMapper(coneMapper)

    yellowSphereActor = vtkActor()
    yellowSphereActor.GetProperty().SetColor(1, 1, 0)
    yellowSphereActor.SetMapper(sphereMapper)
    yellowSphereActor.SetPosition(0, 0, 5)
    yellowSphereActor.GetProperty().SetLighting(False)

    redSphereActor = vtkActor()
    redSphereActor.GetProperty().SetColor(1, 0, 0)
    redSphereActor.SetMapper(sphereMapper)
    redSphereActor.SetPosition(-5, 0, 0)
    redSphereActor.GetProperty().SetLighting(False)

    greenSphereActor = vtkActor()
    greenSphereActor.GetProperty().SetColor(0, 1, 0)
    greenSphereActor.SetMapper(sphereMapper)
    greenSphereActor.SetPosition(0, 0, -5)
    greenSphereActor.GetProperty().SetLighting(False)

    blueSphereActor = vtkActor()
    blueSphereActor.GetProperty().SetColor(0, 0, 1)
    blueSphereActor.SetMapper(sphereMapper)
    blueSphereActor.SetPosition(5, 0, 0)
    blueSphereActor.GetProperty().SetLighting(False)

    # Create the Renderer and assign actors to it. A renderer is like a
    # viewport. It is part or all of a window on the screen and it is
    # responsible for drawing the actors it has.  We also set the background
    # color here.
    ren = vtkRenderer()
    ren.AddActor( coneActor )

    # Finally we create the render window which will show up on the screen.
    # We put our renderer into the render window using AddRenderer. We also
    # set the size to be 300 pixels by 300.

    def rotation():
        renWin = vtkRenderWindow()
        renWin.AddRenderer(ren)
        renWin.SetWindowName('Cone')
        # Now we loop over 360 degrees and render the cone each time.
        for i in range(0,720):
            # render the image
            renWin.Render()
            # rotate the active camera by one degree
            ren.GetActiveCamera().Azimuth(1)
            if i==360:
                renWin.SetWindowName('Cone - 360º')
                print("360º")
                stopflag = input("Press any key to continue...")     

    def interaction_camera():
        renWin = vtkRenderWindow()
        renWin.AddRenderer(ren)
        renWin.SetWindowName('Cone')
        iren = vtkRenderWindowInteractor()
        iren.SetRenderWindow(renWin)
        cam1 = vtkCamera()
        cam1.SetPosition(10,0,0)
        cam1.SetViewUp(0,1,0)
        ren.SetActiveCamera(cam1)
        renWin.Render()
        iren.Initialize()
        iren.Start()

    def interaction_lighting():
        renWin = vtkRenderWindow()
        renWin.AddRenderer(ren)
        renWin.SetWindowName('Cone')
        iren = vtkRenderWindowInteractor()
        iren.SetRenderWindow(renWin)
        cam1 = ren.GetActiveCamera()
        cam1.SetPosition(10,0,0)
        cam1.SetViewUp(0,1,0)
        light = vtkLight()
        light.SetColor(1,1,1)
        light.SetFocalPoint(cam1.GetFocalPoint())
        light.SetPosition(cam1.GetPosition())
        ren.AddLight(light)
        ren.SetActiveCamera(cam1)
        renWin.Render()
        iren.Initialize()
        iren.Start()
    
    def interaction_lighting2():
        ren.AddActor(yellowSphereActor)
        ren.AddActor(redSphereActor)
        ren.AddActor(greenSphereActor)
        ren.AddActor(blueSphereActor)
        renWin = vtkRenderWindow()
        renWin.AddRenderer(ren)
        renWin.SetWindowName('Cone')
        iren = vtkRenderWindowInteractor()
        iren.SetRenderWindow(renWin)
        cam1 = ren.GetActiveCamera()
        cam1.SetPosition(5, 5, 25) # up z - x,y,z
        cam1.SetFocalPoint(0, 0, 0) # center of the scene
        cam1.SetViewUp(0, 1, 0)
        redLight = vtkLight()
        redLight.SetColor(1,0,0)
        redLight.SetPosition(-5,0,0)
        greenLight = vtkLight()
        greenLight.SetColor(0,1,0)
        greenLight.SetPosition(0,0,-5)
        blueLight = vtkLight()
        blueLight.SetColor(0,0,1)
        blueLight.SetPosition(5,0,0)
        yellowLight = vtkLight()
        yellowLight.SetColor(0,1,1)
        yellowLight.SetPosition(0,0,5)
        ren.AddLight(redLight)
        ren.AddLight(greenLight)
        ren.AddLight(blueLight)
        ren.AddLight(yellowLight)
        ren.SetActiveCamera(cam1)
        renWin.Render()
        iren.Initialize()
        iren.Start()

    #rotation()
    #interaction_camera()
    #interaction_lighting()
    interaction_lighting2()

if __name__ == '__main__':
    main()