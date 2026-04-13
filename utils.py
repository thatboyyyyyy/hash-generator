import hashlib

def generate_hash(text, algorithm="sha256"):
    text_bytes = text.encode("utf-8")

    if algorithm == "md5":
        return hashlib.md5(text_bytes).hexdigest()
    elif algorithm == "sha1":
        return hashlib.sha1(text_bytes).hexdigest()
    elif algorithm == "sha256":
        return hashlib.sha256(text_bytes).hexdigest()
    else:
        raise ValueError("Unsupported algorithm")


def verify_hash(text, hash_value, algorithm="sha256"):
    return generate_hash(text, algorithm) == hash_value