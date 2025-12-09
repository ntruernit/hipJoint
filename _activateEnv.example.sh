SERVICE_URL="<service url>"
API_KEY="<IAM api key>"

orchestrate env add -n HIPJOINT -u $SERVICE_URL
orchestrate env activate HIPJOINT --api-key $API_KEY

