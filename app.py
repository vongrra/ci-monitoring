import os
import requests
from datetime import datetime
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# OAuth 2.0 Configuration - uses environment variables for security
OAUTH_CONFIG = {
    'client_id': os.environ.get('OAUTH_CLIENT_ID'),
    'client_secret': os.environ.get('OAUTH_CLIENT_SECRET'),
    'token_url': os.environ.get('OAUTH_TOKEN_URL', 'https://sapit-dataandintegration2-dev.authentication.eu10.hana.ondemand.com/oauth/token'),
    'odata_base_url': os.environ.get('ODATA_BASE_URL', 'https://sapit-dataandintegration2-dev.it-cpi018.cfapps.eu10-003.hana.ondemand.com')
}

@app.route("/")
def home():
    # Check if request wants HTML or JSON
    if request.headers.get('Accept') and 'application/json' in request.headers.get('Accept'):
        return jsonify({"message": "Hello from Python on SAP BTP!"})
    return render_template('index.html')



@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "my-python-service"})

@app.route("/config")
def config_status():
    """Show configuration status (without sensitive data)"""
    return jsonify({
        "oauth_configured": bool(OAUTH_CONFIG['client_id'] and OAUTH_CONFIG['client_secret']),
        "odata_url_configured": bool(OAUTH_CONFIG['odata_base_url']),
        "token_url_configured": bool(OAUTH_CONFIG['token_url']),
        "environment": "production" if os.environ.get('VCAP_APPLICATION') else "local",
        "credentials_source": "environment_variables" if OAUTH_CONFIG['client_id'] else "not_configured"
    })



def get_oauth_token():
    """Get OAuth 2.0 access token using client credentials flow"""
    try:
        # Validate that credentials are configured
        if not OAUTH_CONFIG['client_id'] or not OAUTH_CONFIG['client_secret']:
            print("OAuth credentials not configured. Please set OAUTH_CLIENT_ID and OAUTH_CLIENT_SECRET environment variables.")
            return None
            
        # Using client credentials flow (SAP BTP format)
        token_data = {
            'grant_type': 'client_credentials'
        }
        
        print(f"Making OAuth request to: {OAUTH_CONFIG['token_url']}")
        print(f"Client ID: {OAUTH_CONFIG['client_id'][:200]}...")  # Show first 20 chars
        print(f"Client Secret: {OAUTH_CONFIG['client_secret'][:200]}...")  # Show first 20 chars
        
        # SAP BTP typically uses Basic Authentication for client credentials
        import base64
        credentials = f"{OAUTH_CONFIG['client_id']}:{OAUTH_CONFIG['client_secret']}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        response = requests.post(
            OAUTH_CONFIG['token_url'],
            data=token_data,
            headers={
                'Content-Type': 'application/x-www-form-urlencoded',
                'Authorization': f'Basic {encoded_credentials}'
            },
            timeout=30
        )
        
        print(f"OAuth response status: {response.status_code}")
        
        if response.status_code == 200:
            token_info = response.json()
            print("OAuth token obtained successfully")
            return token_info.get('access_token')
        else:
            print(f"OAuth token request failed: {response.status_code} - {response.text}")
            return None
            
    except Exception as e:
        print(f"Error getting OAuth token: {str(e)}")
        return None

def call_odata_api(access_token=None):
    """Make OData API call to get all log files"""
    try:
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        }
        
        # OData query to get all log files
        odata_url = f"{OAUTH_CONFIG['odata_base_url']}/api/v1/LogFiles"
        
        # Get all records without filtering
        query_params = {
            '$format': 'json'
        }
        
        response = requests.get(odata_url, headers=headers, params=query_params, timeout=30)
        
        if response.status_code == 200:
            return {
                'success': True,
                'data': response.json(),
                'status_code': response.status_code
            }
        else:
            return {
                'success': False,
                'error': f"API call failed: {response.status_code}",
                'message': response.text,
                'status_code': response.status_code
            }
            
    except Exception as e:
        return {
            'success': False,
            'error': f"Exception during API call: {str(e)}",
            'status_code': 500
        }

@app.route("/submit-form", methods=['POST'])
def submit_form():
    """Handle request to fetch all log files via OData API call"""
    try:
        app.logger.info("Fetching all log files from OData API")
        
        # Get OAuth token
        access_token = get_oauth_token()
        if not access_token:
            return jsonify({
                'success': False,
                'error': 'Failed to obtain OAuth access token'
            }), 401
        
        # Make OData API call to get all log files
        api_result = call_odata_api(access_token)
        
        # Return result
        return jsonify({
            'success': api_result['success'],
            'data': api_result.get('data'),
            'error': api_result.get('error'),
            'message': api_result.get('message'),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    print(f"Starting app on port {port}")
    app.run(host="0.0.0.0", port=port, debug=False)