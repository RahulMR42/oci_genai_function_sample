# Copyright (c) 2025 Oracle and/or its affiliates.
## All rights reserved. The Universal Permissive License (UPL), Version 1.0 as shown at http://oss.oracle.com/licenses/upl
from oci.auth.signers import get_resource_principals_signer as rs
from oci.retry import DEFAULT_RETRY_STRATEGY as ds
from oci.generative_ai_inference import GenerativeAiInferenceClient as gc
import logging
import json
import os


def oci_controller():
    """
    Init the Genai contoller class 
    """
    logging.getLogger().info("With in controller class")
    OCI_CONFIG = {}
    signer = rs()
    logging.getLogger().info("Resource principal signer loaded")
    region = os.getenv('OCI_REGION',default="us-chicago-1")
    CLIENT_KWARGS = {
        "retry_strategy": ds,
        "timeout": (10, 240),  # default timeout config for OCI Gen AI service
        }
    CLIENT_KWARGS.update({'config': OCI_CONFIG})
    CLIENT_KWARGS.update({'signer': signer})
    try:
        logging.getLogger().info("Initiating genai sdk client")
        generative_ai_inference_client = gc(**CLIENT_KWARGS)
        logging.getLogger().info("Initiated genai sdk client")
        return generative_ai_inference_client
    except Exception as error:
        logging.getLogger().error(f"Error in Generative AI Controller: {str(error)}")
        return json.dumps({"error": str(error)})