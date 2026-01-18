# ==================== IMPORTS ====================
# These are the libraries we need to make our application work

import os               # For working with files and folders on your computer
import time             # For getting current time and adding delays
import logging          # For recording what the program is doing (helpful for debugging)

# Flask is a web framework - it helps us create a web server
from flask import Flask, request, send_file, jsonify

# CORS allows web browsers to safely communicate with our server
from flask_cors import CORS

# wraps is a helper for preserving function metadata (advanced feature)
from functools import wraps

# ==================== CONFIGURATION ====================
# This section sets up how our application will work

# Configure logging to show INFO level messages
# This helps us see what's happening when the program runs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the Flask web application
# __name__ tells Flask the name of our module
app = Flask(__name__)

# Enable CORS (Cross-Origin Resource Sharing)
# This allows web pages from other websites to talk to our server
CORS(app)

# Define where we'll save the generated videos
# os.path.abspath gets the full path to the "outputs" folder
OUTPUT_DIR = os.path.abspath("outputs")

# Create the outputs directory if it doesn't exist
# exist_ok=True means "don't complain if it already exists"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==================== IMPORT OUR AGENTS ====================
# Agents are separate modules that handle specific tasks
# We import them here so we can use their functions

# Import the script generation function
# This agent writes the motivational message for the video
from agents.script_agent import generate_script

# Import the video creation function
# This agent combines images, voice, and music into a video
from agents.presenter_agent import generate_video_from_uploads

# ==================== MAIN ROUTE - GENERATE VIDEO ====================
# This is the main endpoint that handles video creation requests
# @app.route decorator tells Flask what URL triggers this function
# methods=["POST"] means this only responds to POST requests (sending data)

@app.route("/generate-video", methods=["POST"])
def generate_video():
    # This function handles the entire video generation process
    # It receives user data, processes it, and returns the result
    try:
        # ==================== GET USER INPUT ====================
        # Extract the uploaded image files from the request
        # request.files contains all uploaded files
        image_files = [
            request.files.get("image_1"),  # First uploaded image
            request.files.get("image_2"),  # Second uploaded image
            request.files.get("image_3"),  # Third uploaded image
        ]

        # Extract form data (text information from user)
        profession = request.form.get("profession")  # What the child wants to be
        country = request.form.get("country")        # Where the child lives
        name = request.form.get("name")              # Child's name (optional)
        
        # ==================== LOG AND VALIDATE INPUT ====================
        # Record what we received for debugging purposes
        logger.info(f"Received parameters - Name: {name}, Profession: {profession}, Country: {country}")

        # Check if we got all 3 required images
        # all() returns True only if all items in the list are truthy
        if not all(image_files):
            # Return error response with HTTP status 400 (Bad Request)
            return jsonify({"error": "3 images required"}), 400

        # Check if required text fields are provided
        if not profession or not country:
            return jsonify({"error": "profession and country required"}), 400

        # ==================== STEP 1: GENERATE SCRIPT ====================
        # Ask the script agent to create a personalized motivational message
        # Pass the user's information to customize the script
        logger.info("Generating script")
        script = generate_script(profession=profession, country=country, name=name)

        # ==================== STEP 2: SET OUTPUT LOCATION ====================
        # Create a unique filename using current timestamp
        # time.time() gives seconds since 1970 (Unix epoch)
        # int() converts to whole number
        # This ensures each video has a unique name
        output_path = os.path.join(
            OUTPUT_DIR,                    # Our outputs folder
            f"video_{int(time.time())}.mp4" # Filename like "video_1768754274.mp4"
        )

        # ==================== STEP 3: CREATE THE VIDEO ====================
        # Call the video creation agent with all our data
        # This is where the magic happens - combining everything into a video
        logger.info("Creating video")
        generate_video_from_uploads(
            image_files=image_files,    # The 3 images user uploaded
            script=script,             # The generated motivational text
            output_path=output_path    # Where to save the final video
        )

        # ==================== STEP 4: VERIFY VIDEO WAS CREATED ====================
        # Small delay to let the system finish writing the file
        # This prevents issues on Windows where files might be locked
        time.sleep(0.5)  # Wait half a second

        # Check if video file exists and is reasonably sized
        # os.path.exists checks if file was created
        # os.path.getsize gets file size in bytes
        # < 1000 bytes probably means something went wrong
        if not os.path.exists(output_path) or os.path.getsize(output_path) < 1000:
            raise RuntimeError("Video file was not written correctly")

        # ==================== STEP 5: RETURN SUCCESS RESPONSE ====================
        # Send back a success message with the video location
        # jsonify converts Python dictionary to JSON format
        # JSON is a standard way to send data over the web
        return jsonify({
            "video_path": output_path,           # Tell client where to find the video
            "message": "Video generated successfully"  # Friendly success message
        })

    # ==================== ERROR HANDLING ====================
    # If anything goes wrong in the try block above, this catches it
    except Exception as e:
        # Log the full error details for debugging
        logger.exception("Generation failed")
        
        # Return error response with HTTP status 500 (Internal Server Error)
        # str(e) converts the exception to readable text
        return jsonify({"error": str(e)}), 500


# ==================== VIDEO SERVING ROUTE ====================
# This route serves video files to users
# <path:filename> captures the filename from the URL
@app.route('/serve-video/<path:filename>')
def serve_video(filename):
    """Serve video file from outputs directory"""
    try:
        # ==================== SECURITY CHECKS ====================
        # Prevent directory traversal attacks (trying to access files outside outputs folder)
        import urllib.parse
        
        # Decode URL-encoded characters in filename
        filename = urllib.parse.unquote(filename)
        
        # Create absolute paths for security comparison
        # os.path.join combines folder and filename
        # os.path.abspath converts to full path
        requested_path = os.path.abspath(os.path.join(OUTPUT_DIR, filename))
        outputs_abs_path = os.path.abspath(OUTPUT_DIR)
        
        # Security check: ensure requested file is inside outputs directory
        # startswith checks if one string begins with another
        if not requested_path.startswith(outputs_abs_path):
            return jsonify({"error": "Invalid file path"}), 400
        
        # Check if the requested file actually exists
        if not os.path.exists(requested_path):
            return jsonify({"error": "File not found"}), 404
            
        # Serve the video file with correct MIME type
        # mimetype='video/mp4' tells browser this is a video file
        return send_file(requested_path, mimetype='video/mp4')
    # ==================== VIDEO SERVING ERROR HANDLING ====================
    except Exception as e:
        # Log any errors that occur while serving videos
        logger.exception("Error serving video")
        
        # Return error response
        return jsonify({"error": str(e)}), 500


# ==================== APPLICATION STARTUP ====================
# This is the entry point - where the program starts running
# if __name__ == "__main__": means "only run this when file is executed directly"

if __name__ == "__main__":
    # Start the Flask web server
    app.run(
        host="127.0.0.1",    # Listen only on localhost (local machine)
        port=5000,           # Port number (5000 is Flask's default)
        debug=False,         # Disable debug mode for production
        threaded=False       # IMPORTANT: Disable threading on Windows to prevent file locking issues
    )


# ==================== AUTOMATIC CLEANUP SYSTEM ====================
# This background process keeps our outputs folder clean
# It removes old video files to save disk space

import threading  # For running cleanup in the background

def cleanup_old_files():
    """Clean up video files older than 1 hour"""
    import time
    import os
    
    # Infinite loop - runs forever
    while True:
        # Wait for 1 hour (3600 seconds) before next cleanup
        time.sleep(3600)
        
        try:
            # Get current time for comparison
            current_time = time.time()
            
            # Look at all files in the outputs directory
            # os.listdir returns a list of filenames
            for filename in os.listdir(OUTPUT_DIR):
                # Create full path to the file
                filepath = os.path.join(OUTPUT_DIR, filename)
                
                # Check if it's actually a file (not a folder)
                if os.path.isfile(filepath):
                    # Get file's last modification time
                    # os.path.getmtime returns timestamp of last change
                    file_modified_time = os.path.getmtime(filepath)
                    
                    # Calculate file age in seconds
                    file_age = current_time - file_modified_time
                    
                    # Remove files older than 1 hour (3600 seconds)
                    if file_age > 3600:
                        os.remove(filepath)  # Delete the old file
                        logger.info(f"Cleaned up old video file: {filename}")
        
        # Catch any errors during cleanup
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")

# ==================== START CLEANUP THREAD ====================
# Create and start the background cleanup process

# Create a new thread that runs cleanup_old_files
# daemon=True means the thread will stop when main program stops
# This runs cleanup in the background without blocking the web server

cleanup_thread = threading.Thread(target=cleanup_old_files, daemon=True)

cleanup_thread.start()  # Start the cleanup thread