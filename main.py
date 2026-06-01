from controllers.main_controller import MainController
from views.main_view import MainView

def main():
    # Initialize Controller
    controller = MainController()
    
    # Initialize View with Controller
    view = MainView(controller)
    
    # Link View back to Controller
    controller.set_view(view)
    
    # Start Application
    controller.run()

if __name__ == "__main__":
    main()
