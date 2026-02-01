#!/usr/bin/expect -f

# Configuration
set timeout -1
set host "10.19.95.188"
set user "pi"
set password "pi"
set local_tar "project_deploy.tar.gz"
set remote_dest "/home/pi/"
set project_dir "chemical_calculator_pi"

# 1. Transfer the tarball
spawn scp $local_tar $user@$host:$remote_dest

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

# 2. Extract on Pi
# We ensure the directory exists, clean it, and extract
set extract_cmd "rm -rf $project_dir && mkdir -p $project_dir && tar -xzf $local_tar -C $project_dir && rm $local_tar"
spawn ssh $user@$host "cd $remote_dest && $extract_cmd"

expect {
    "password:" {
        send "$password\r"
    }
}
expect eof
