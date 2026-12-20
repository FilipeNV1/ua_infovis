from vtkmodules.all import *

class vtkMyCallback(object):
    def __init__(self, renderer):
        self.ren = renderer

    def __call__(self, caller, ev):
        print(caller.GetClassName(), 'Event Id:', ev)
        print("Camera Position: %f, %f, %f" % (self.ren.GetActiveCamera().GetPosition()[0],self.ren.GetActiveCamera().GetPosition()[1],self.ren.GetActiveCamera().GetPosition()[2]))

def main():
    
    coneSource = vtkSphereSource()
    property = vtkProperty()
    property.SetColor(1.0, 0.3882, 0.2784)
    property.SetDiffuse(0.7)
    property.SetSpecular(0.4)
    property.SetSpecularPower(20)

    coneMapper = vtkPolyDataMapper()
    coneMapper.SetInputConnection( coneSource.GetOutputPort() )

    coneActor = vtkActor()
    coneActor2 = vtkActor()
    coneActor.SetMapper(coneMapper)
    coneActor2.SetMapper(coneMapper)
    coneActor.GetProperty().SetColor(0.2, 0.63, 0.79)
    coneActor.GetProperty().SetDiffuse(0.7)
    coneActor.GetProperty().SetSpecular(0.4)
    coneActor.GetProperty().SetSpecularPower(20)
    coneActor2.SetPosition(0, 2, 0)
    coneActor2.SetProperty(property)

    coneActor.GetProperty().SetOpacity(0.5)
    coneActor2.GetProperty().SetOpacity(0.5)    
    coneActor2.GetProperty().SetInterpolationToPhong()  

    ren = vtkRenderer()
    ren2 = vtkRenderer()
    ren.AddActor( coneActor )
    ren.AddActor( coneActor2 )
    ren2.AddActor( coneActor )
    ren2.AddActor( coneActor2 )
    ren.SetBackground(0.1, 0.2, 0.4)
    ren2.SetBackground(0.2, 0.3, 0.4)
    ren.SetViewport(0, 0, 0.5, 1)
    ren2.SetViewport(0.5, 0, 1, 1)
    ren.ResetCamera()
    ren2.ResetCamera()
    ren2.GetActiveCamera().Azimuth(90)

    mo1 = vtkMyCallback(ren)
    mo2 = vtkMyCallback(ren2)
    ren.AddObserver(vtkCommand.AnyEvent,mo1)
    ren2.AddObserver(vtkCommand.AnyEvent,mo2)

    renWin = vtkRenderWindow()
    renWin.AddRenderer(ren)
    renWin.AddRenderer(ren2)
    renWin.SetSize(600, 300)
    renWin.SetWindowName('Sphere')

    iren = vtkRenderWindowInteractor()
    iren.SetRenderWindow(renWin)
    iren.Initialize()
    iren.Start()


if __name__ == '__main__':
    main()