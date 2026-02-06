from parser import parse_line

def detect_sqli(log_dict):
    payload=log_dict.get('request','').upper()
    signatures=["UNION SELECT","OR '1'='1", "DROP TABLE", "--"]
    for sig in signatures:
        if sig in payload:
            return True
    return False

def detect_xss(log_dict):
    payload=log_dict.get('request','').upper()
    signatures=["<SCRIPT>","JAVASCRIPT:","ONLOAD=","ALERT()","<IMG"]
    for sig in signatures:
        if sig in payload:
            return True
    return False

def detect_traversal(log_dict):
    payload=log_dict.get('request','').upper()
    signatures=["../","./","%2e%2e","%2e%2f","..\\","/ETC/PASSWD"]
    for sig in signatures:
        if sig in payload:
            return True
    return False

if __name__=="__main__":
    with open("access.log","r") as f:
        for line in f:
            log_dict=parse_line(line)
            if log_dict:
                if detect_sqli(log_dict):
                    print('SQLI DETECTED')
                elif detect_xss(log_dict):
                    print('XSS DETECTED')
                elif detect_traversal(log_dict):
                    print('TRVERSAL DETECTED')
                else:
                    print('NO THREATS DETECTED')
