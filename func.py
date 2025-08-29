# Copyright (c) 2025 Oracle and/or its affiliates.
## All rights reserved. The Universal Permissive License (UPL), Version 1.0 as shown at http://oss.oracle.com/licenses/upl

import io
import json
import logging
from oci.util import to_dict
from fdk import response
from ocigenai import oci_controller
logging.getLogger().info("Loading the controller")
generative_ai_inference_client = oci_controller()
logging.getLogger().info("Loaded the controller")

def chat(data):
    """
    Function to run chat router against OCI Genai,
    Input : Json body
    Output : 
    """
    try:
        logging.getLogger().info("Initiating genai chat")
        chat_response = generative_ai_inference_client.chat(data)
        logging.getLogger().info("Received the response from  genai chat")
        return chat_response
    except Exception as error:
        logging.getLogger().error(f"Error in Generative AI Chat function: {str(error)}")
        return json.dumps({"error": str(error)})

    
def handler(ctx, data: io.BytesIO = None):
    """
    Function handler code.
    """
    try:
        body = json.loads(data.getvalue())
        result = chat(data=body)
        logging.getLogger().info(str(result))
        return response.Response(
            ctx, 
            response_data=result.data,
            headers={"Content-Type": "application/json"})

    except Exception as error:
        logging.getLogger().error(f"Error in Generative AI function: {str(error)}")
        return json.dumps({"error": f"Error in Generative AI function - {str(error)}","details":str(result)})
    
