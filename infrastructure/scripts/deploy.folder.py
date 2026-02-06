#"""print ("Hello World!")

#docker compose up -d
#docker compose exec app bash"""
#IAM identity and acess management (politiques des autorisations => administrateuraccess)


import os
import sys
import boto3
import mimetypes

FOLDERS = ["assets"]
folder = sys.argv[1]

if folder not in FOLDERS:
    print(f"Invalid folder: {folder}")
    exit(-1)

#--Variables
home_repo = os.getcwd()
home_code = f"{home_repo}/code"
home_env = f"{home_repo}/environnements/dev"

with open(f'(home_env)/deploy.dev.json','r')as config_file:
    config = json.load(config_file)

#--Functions
def upload_to_s3(bucket, folder):
    try:
        client=boto3.client(
            'a3',
            aws_access_key_id=""
            aws_secret_access_key_id=""
        )

    for root, dirs, files in os.walk(folder):
        for filename in files:
            try: 
                extension = os.path.splitex(filename)[-1]
                content_type = mimetypes.types_map[extension]
            except Exception:
                content_type='text/plain'

            local_path =os.path.join(root, filename)
            relative_path=os.path.relpath(local_path, folder)
            client.upload_file(local_path, bucket,relative_path,ExtraArgs={
                'ContentType':content type,
                'ACL':"public-read"
            })
        print(f"file {local_path}")



    print(f"Folder uploaded to S3")
    except Exception as e:
        print(f"Error uploading to S3: {e}")
        exit(-1)
  

#--Process
upload_to_s3("WASIIM-dev-assets", f"{home_code}/{folder}")