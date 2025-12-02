#!/usr/bin/env bash
# Deployment helper for Render: run Django migrations and collect static files
set -e

echo "Locating manage.py..."
if [ -f "manage.py" ]; then
	PROJECT_DIR='.'
else
	# Try to locate a subdirectory that contains manage.py (common case: actividad 1)
	PROJECT_DIR=$(for d in */ ; do if [ -f "${d}manage.py" ]; then echo "$d"; break; fi; done)
	# Remove trailing slash if present
	PROJECT_DIR=${PROJECT_DIR%/}
fi

if [ -n "$PROJECT_DIR" ]; then
	echo "Found manage.py in: $PROJECT_DIR"
	cd "$PROJECT_DIR"
else
	echo "manage.py not found in repo root or first-level directories — attempting commands in current dir"
fi

echo "Running migrations..."
python manage.py migrate --noinput

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Deployment build steps completed."

exit 0
