from vtkmodules.all import *

def main():
    planeSource = vtkPlaneSource()

    MyTransform = vtkTransform()
    MyTransform.Translate(0, 0, -1)
    MyFilter = vtkTransformFilter() 
    MyFilter.SetTransform(MyTransform)
    MyFilter.SetInputConnection(planeSource.GetOutputPort())

    planeSource.SetOrigin(-1, -1, 0)
    planeSource.SetPoint1(0.89, 0, 0)
    planeSource.SetPoint2(0, 0.89, 0)
    JPGReader = vtkJPEGReader()
    JPGReader.SetFileName("./images/lena.JPG")
    JPGReader.Update()
    aText = vtkTexture()
    aText.SetInputConnection( JPGReader.GetOutputPort() )

    planeMapper = vtkPolyDataMapper()
    planeMapper.SetInputConnection( MyFilter.GetOutputPort() )

    planeActor = vtkActor()
    planeActor.SetMapper(planeMapper)
    planeActor.SetTexture(aText)

    ren = vtkRenderer()
    ren.AddActor( planeActor )
    ren.SetBackground(0.1, 0.2, 0.4)
    ren.ResetCamera()

    renWin = vtkRenderWindow()
    renWin.AddRenderer(ren)
    renWin.SetSize(600, 300)
    renWin.SetWindowName('Plane')

    iren = vtkRenderWindowInteractor()
    iren.SetRenderWindow(renWin)
    iren.Initialize()
    iren.Start()

if __name__ == '__main__':
    main()