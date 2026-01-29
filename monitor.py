import argparse
import logging
import time
import psutil

logging.basicConfig(filename='system.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s:%(message)s')

def monitor_system(interval, cpu_thresh, mem_thresh):
    while True:
        cpu = psutil.cpu_percent(interval=1)
        mem = psutil.virtual_memory().percent

        logging.info(f'CPU usage: {cpu}%, Memory usage: {mem}%')

        if cpu > cpu_thresh:
            logging.warning(f'High CPU usage detected: {cpu}%')
        if mem > mem_thresh:
            logging.warning(f'High Memory usage detected: {mem}%')

        time.sleep(interval)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='System resource monitor')
    parser.add_argument('--interval', type=int, default=5, help='Seconds between checks')
    parser.add_argument('--cpu-threshold', type=int, default=80, help='CPU usage warning threshold')
    parser.add_argument('--mem-threshold', type=int, default=80, help='Memory usage warning threshold')

    args = parser.parse_args()

    monitor_system(args.interval, args.cpu_threshold, args.mem_threshold)
