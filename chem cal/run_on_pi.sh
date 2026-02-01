#!/usr/bin/expect -f

set timeout -1
set host "192.168.1.2"
set user "pi"
set password "pi"
set remote_dir "/home/pi/chemical_calculator_pi"

# Command to run on the Pi:
# 1. Go to dir
# 2. Set Display
# 3. Create/Activate proper venv (ignoring the Mac one)
# 4. Install deps
# 5. Run app
set cmd "cd $remote_dir && export DISPLAY=:0 && echo 'Setting up environment...' && if \[ ! -d \".venv_pi\" \]; then python3 -m venv .venv_pi --system-site-packages; fi && source .venv_pi/bin/activate && pip install -r requirements.txt && echo 'Launching App...' && python main.py"

spawn ssh $user@$host $cmd

expect {
    "Are you sure you want to continue connecting" {
        send "yes\r"
        exp_continue
    }
    "password:" {
        send "$password\r"
    }
}

# Interact allows the user to see output and Ctrl+C if needed, 
# but for a script we might just want to wait for eof or handle it.
# interact
expect eof
