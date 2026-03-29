from google.adk.tools.toolbox_toolset import ToolboxToolset
import os

# def get_toolbox_toolset():
#     return ToolboxToolset(server_url="http://127.0.0.1:5000")

TOOLBOX_URL = os.getenv("TOOLBOX_URL","YOUR_CLOUD_RUN_DEPLOYMENT_URL")

def get_toolbox_toolset():
    return ToolboxToolset(server_url=TOOLBOX_URL)