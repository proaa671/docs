
import os
import sys
import traceback

# Add error handling
try:
    # Set up Python paths
    app_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(app_dir, 'app'))
    
    # Import and run the main app
    from main import HydraApp
    HydraApp().run()
except Exception as e:
    # Write error to a file for debugging
    error_log = os.path.join(os.path.dirname(app_dir), 'hydra_error.log')
    with open(error_log, 'w') as f:
        f.write(str(e) + '\n')
        f.write(traceback.format_exc())
