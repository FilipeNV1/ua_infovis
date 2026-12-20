from vtkmodules.all import *

def main():

    coneSource = vtkConeSource()
    sphereSource = vtkSphereSource()
    glyph = vtkGlyph3D()
    glyph.SetSourceConnection(coneSource.GetOutputPort())
    glyph.SetInputConnection(sphereSource.GetOutputPort())
    coneMapper = vtkPolyDataMapper()
    coneMapper.SetInputConnection( glyph.GetOutputPort() )

    coneActor = vtkActor()
    coneActor.SetMapper(coneMapper)
    coneActor.GetProperty().SetColor(0.2, 0.63, 0.79)

    ren = vtkRenderer()
    ren.AddActor( coneActor )
    ren.SetBackground(0.1, 0.2, 0.4)
    ren.ResetCamera()
    renWin = vtkRenderWindow()
    renWin.AddRenderer(ren)
    renWin.SetSize(600, 300)
    renWin.SetWindowName('Cone')

    iren = vtkRenderWindowInteractor()
    iren.SetRenderWindow(renWin)
    iren.Initialize()
    iren.Start()

if __name__ == '__main__':
    main()
