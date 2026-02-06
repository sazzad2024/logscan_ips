import csv
import os 


def save_to_csv(log_dict,threats):
    file_exists=os.path.isfile('alerts.csv')

    with open ('alerts.csv', mode='a', newline='') as file:
        writer=csv.writer(file)

    
        if not file_exists:
            writer.writerow(['IP Address','Timestamp','Request','Threat'])
        

        location=log_dict.get('ip','Unknown')
        time=log_dict.get('timestamp','Unknown')
        request=log_dict.get('request','Unknown')
        threats_str=';'.join(threats)
        
        writer.writerow([location,time,request,threats_str])
        
