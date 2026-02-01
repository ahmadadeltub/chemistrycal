#!/usr/bin/expect -f

set timeout 20
set host "192.168.1.2"
set user "pi"
set password "pi2026"

spawn ssh $user@$host "sudo reboot"

expect {
    "Are you sure you want to continue connecting" {
        send "yes\r"
        exp_continue
    }
    "password:" {
        send "$password\r"
        exp_continue
    }
    eof
}
