# Secure Deployment Instructions

## Option 1: Environment Variables via CF CLI (Recommended)

```bash
# Set credentials as environment variables
cf set-env my-python-service OAUTH_CLIENT_ID "your-client-id"
cf set-env my-python-service OAUTH_CLIENT_SECRET "your-client-secret"

# Deploy with clean manifest
cf push

# Verify configuration
cf env my-python-service
```

## Option 2: Secret Manifest File

```bash
# Copy the template
cp manifest.yml manifest-with-secrets.yml

# Edit manifest-with-secrets.yml and add your credentials in the env section:
# env:
#   OAUTH_CLIENT_ID: "your-client-id"
#   OAUTH_CLIENT_SECRET: "your-client-secret"

# Deploy using secret manifest
cf push -f manifest-with-secrets.yml
```

## Option 3: SAP BTP Service Binding (Most Secure)

```bash
# Create service instance
cf create-service xsuaa application my-oauth-service -c '{"xsappname":"my-python-service"}'

# Bind service to app
cf bind-service my-python-service my-oauth-service

# Deploy
cf push

# Access credentials via VCAP_SERVICES environment variable
```

## Security Notes

- ✅ Never commit credentials to Git
- ✅ Use environment variables or service bindings
- ✅ manifest-with-secrets.yml is gitignored
- ✅ Regular manifest.yml is safe to commit