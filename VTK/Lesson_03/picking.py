from vtkmodules.all import *

class vtkMyCallback:

    def __init__(self, picker, markerActor, textMapper, textActor):
        self.picker = picker
        self.markerActor = markerActor
        self.textMapper = textMapper
        self.textActor = textActor

    def __call__(self, caller, event):
        print("Pick event occurred!")

        # Get selected 3D coordinates
        position = self.picker.GetPickPosition()

        # Get selected 2D screen coordinates
        selection = self.picker.GetSelectionPoint()

        print("Selected point:", position)

        # Move the marker sphere to the selected point
        self.markerActor.SetPosition(position)
        self.markerActor.VisibilityOn()

        # Display the 3D coordinates as text
        self.textMapper.SetInput(
            "X: {:.2f}\nY: {:.2f}\nZ: {:.2f}".format(
                position[0], position[1], position[2]
            )
        )

        # Place text near the mouse click
        self.textActor.SetPosition(
            selection[0] + 10,
            selection[1] + 10
        )
        self.textActor.VisibilityOn()

def main():

    sphereSource = vtkSphereSource()
    sphereSource.SetThetaResolution(12)
    sphereSource.SetPhiResolution(12)

    coneSource = vtkConeSource()
    glyph = vtkGlyph3D()
    glyph.SetSourceConnection(coneSource.GetOutputPort())
    glyph.SetInputConnection(sphereSource.GetOutputPort())
    coneMapper = vtkPolyDataMapper()
    coneMapper.SetInputConnection(glyph.GetOutputPort())
    coneActor = vtkActor()
    coneActor.SetMapper(coneMapper)
    coneActor.GetProperty().SetColor(0.2, 0.63, 0.79)

    markerSource = vtkSphereSource()
    markerSource.SetRadius(0.08)
    markerSource.SetThetaResolution(16)
    markerSource.SetPhiResolution(16)
    markerMapper = vtkPolyDataMapper()
    markerMapper.SetInputConnection(markerSource.GetOutputPort())
    markerActor = vtkActor()
    markerActor.SetMapper(markerMapper)
    markerActor.GetProperty().SetColor(1, 0, 0)
    markerActor.VisibilityOff()

    textMapper = vtkTextMapper()
    textMapper.GetTextProperty().SetFontFamilyToCourier()
    textMapper.GetTextProperty().SetBold(1)
    textMapper.GetTextProperty().SetJustificationToCentered()
    textActor = vtkActor2D()
    textActor.SetMapper(textMapper)
    textActor.VisibilityOff()

    ren = vtkRenderer()
    ren.AddActor(coneActor)
    ren.AddActor(markerActor)
    ren.AddActor(textActor)
    ren.SetBackground(0.1, 0.2, 0.4)
    ren.ResetCamera()
    renWin = vtkRenderWindow()
    renWin.AddRenderer(ren)
    renWin.SetSize(600, 300)
    renWin.SetWindowName("Point Picking")

    iren = vtkRenderWindowInteractor()
    iren.SetRenderWindow(renWin)

    myPicker = vtkPointPicker()
    myPicker.SetTolerance(0.05)
    mo1 = vtkMyCallback(
        myPicker,
        markerActor,
        textMapper,
        textActor
    )

    myPicker.AddObserver(vtkCommand.EndPickEvent, mo1)

    # Associate picker with interactor
    iren.SetPicker(myPicker)
    iren.Initialize()
    iren.Start()

if __name__ == '__main__':
    main()
