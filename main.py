import argparse
from utils import generate_hash, verify_hash

def main():
    parser = argparse.ArgumentParser(description="Hash Generator CLI Tool")

    parser.add_argument("text", help="Text to hash")
    parser.add_argument(
        "--algo",
        choices=["md5", "sha1", "sha256"],
        default="sha256",
        help="Hashing algorithm"
    )
    parser.add_argument(
        "--verify",
        help="Verify hash against input text"
    )

    args = parser.parse_args()

    if args.verify:
        result = verify_hash(args.text, args.verify, args.algo)
        print("✅ Match!" if result else "❌ Does not match.")
    else:
        hashed = generate_hash(args.text, args.algo)
        print(f"{args.algo.upper()} hash: {hashed}")

if __name__ == "__main__":
    main()