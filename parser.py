import re

def parse_line(line):

    pattern = r'(\S+)\s+-\s+-\s+\[(.*?)\]\s+"(.*?)"\s+(\d{3})\s+(\d+)'
    match = re.search(pattern, line)
    if match:
        return {
            "ip":match.group(1),
            "timestamp":match.group(2),
            "request":match.group(3),
            "status":match.group(4),
            "size":match.group(5)
        }
    return None


if __name__=="__main__":
    all_logs = []
    with open("access.log", "r") as f:
        for line in f:
           log_dict = parse_line(line)
           if log_dict:
               all_logs.append(log_dict)
    print(all_logs)
    # print(len(all_logs))
    # print(all_logs[9])
    # print(all_logs[9]['size'])
