#!/usr/bin/expect -f

set timeout -1
set host "192.168.1.2"
set user "pi"
set password "pi2026"
set source "/Users/ahmadtubaishat/Desktop/chem cal/chemical_calculator_pi"
set dest "/home/pi/"

spawn scp -r $source $user@$host:$dest

expect {
    "Are you sure you want to continue connecting" {
        send "yes\r"
        exp_continue
    }
    "password:" {
        send "$password\r"
    }
}

expect eof
