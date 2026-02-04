#!/bin/bash
set -e

#checks if app name was given
if [ -z "$1" ]; then
    echo " Usage: ./create_app.sh <app_name>"
    echo "   Example: ./create_app.sh projects"
    exit 1
fi

APP_NAME=$1

echo " Creating Django app: $APP_NAME..."

# Ensure apps/ exists
mkdir -p apps
touch apps/__init__.py

# Create app
cd apps
echo "Creating $APP_NAME..."
python ../manage.py startapp $APP_NAME

# Fix apps.py (change name)
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    sed -i '' "s/name = '$APP_NAME'/name = 'apps.$APP_NAME'/" $APP_NAME/apps.py
else
    # Linux
    sed -i "s/name = '$APP_NAME'/name = 'apps.$APP_NAME'/" $APP_NAME/apps.py
fi

cd ..

echo ""
echo " App '$APP_NAME' created in apps/$APP_NAME/"
echo ""
echo " Don't forget to add to INSTALLED_APPS:"
echo "    'apps.$APP_NAME',"