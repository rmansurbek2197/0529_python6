import os
import shutil
import datetime
import schedule
import time

def backup_files(source, destination):
    for root, dirs, files in os.walk(source):
        for file in files:
            src_file = os.path.join(root, file)
            dest_file = os.path.join(destination, file)
            if os.path.isfile(dest_file):
                if os.path.getsize(src_file) != os.path.getsize(dest_file):
                    shutil.copy2(src_file, dest_file)
            else:
                shutil.copy2(src_file, dest_file)

def main():
    source = '/path/to/source'
    destination = '/path/to/destination'
    backup_files(source, destination)
    print('Backup completed successfully')

def scheduler():
    schedule.every(1).day.at("00:00").do(main)
    while True:
        schedule.run_pending()
        time.sleep(1)

def log_backup():
    log_file = 'backup_log.txt'
    with open(log_file, 'a') as log:
        log.write(f'Backup done at {datetime.datetime.now()}\n')

def main_with_log():
    main()
    log_backup()

def check_folder():
    if not os.path.exists('/path/to/destination'):
        os.makedirs('/path/to/destination')

def check_size():
    total, used, free = shutil.disk_usage('/path/to/destination')
    if free < 10 * 1024 * 1024 * 1024:
        print('Low disk space')

def run_all():
    check_folder()
    check_size()
    main_with_log()
    scheduler()

run_all()