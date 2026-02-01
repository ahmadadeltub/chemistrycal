#!/bin/bash
# Redirect all output to log file
LOGFILE="/home/pi/chem_cal_launch.log"
exec > "$LOGFILE" 2>&1

echo "Launch script started at $(date)"
echo "Waiting for Display..."

# Export display - force :0 if not set
export DISPLAY=${DISPLAY:-:0}
export QT_QPA_PLATFORM=xcb
echo "Using DISPLAY=$DISPLAY with QT_QPA_PLATFORM=$QT_QPA_PLATFORM"

# Wait for X server to be active
MAX_ATTEMPTS=30
for ((i=1; i<=MAX_ATTEMPTS; i++)); do
    if xset q &>/dev/null; then
        echo "X server is ready."
        break
    else
        echo "Waiting for X server (attempt $i/$MAX_ATTEMPTS)..."
        sleep 1
    fi
done

# Navigate to directory
cd /home/pi/chemical_calculator_pi || { echo "Failed to cd to directory"; exit 1; }

# Activate virtual environment
if [ -f ".venv_pi/bin/activate" ]; then
    echo "Activating virtual environment..."
    source .venv_pi/bin/activate
else
    echo "Virtual environment not found!"
    exit 1
fi

# Run application
echo "Starting main.py..."
# Force standard output to be unbuffered
python -u main.py

EXIT_CODE=$?
echo "Application exited with code $EXIT_CODE"
if [ $EXIT_CODE -ne 0 ]; then
    echo "CRITICAL: Application crashed."
fi
