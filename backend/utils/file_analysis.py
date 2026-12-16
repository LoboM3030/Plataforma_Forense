import hashlib, os, magic, datetime

def analyze_file(filepath):
    info = {}
    info['filename'] = os.path.basename(filepath)
    info['size'] = os.path.getsize(filepath)
    info['type'] = magic.from_file(filepath, mime=True)
    info['md5'] = hashlib.md5(open(filepath,'rb').read()).hexdigest()
    info['sha256'] = hashlib.sha256(open(filepath,'rb').read()).hexdigest()
    info['created_at'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return info
