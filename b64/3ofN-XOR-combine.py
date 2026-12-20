import base64

# Function to reconstruct the secret from 3 shares
def reconstruct_secret(share1_b64, share2_b64, share3_b64):
    # Convert base64 shares back to bytes
    share1 = base64.b64decode(share1_b64)
    share2 = base64.b64decode(share2_b64)
    share3 = base64.b64decode(share3_b64)

    # XOR the 3 shares to recover the secret
    secret_bytes = bytes([b1 ^ b2 ^ b3 for b1, b2, b3 in zip(share1, share2, share3)])

    try:
        secret = secret_bytes.decode('utf-8')
        return secret
    except UnicodeDecodeError:
        return None

# Prompt the user for 3 shares
def prompt_for_shares():
    print("Enter 3 shares (base64 format) to reconstruct the secret:")
    share1 = input("Share 1: ").strip()
    share2 = input("Share 2: ").strip()
    share3 = input("Share 3: ").strip()
    
    # Attempt to reconstruct the secret
    secret = reconstruct_secret(share1, share2, share3)
    if secret:
        print(f"\nReconstructed Secret: {secret}")
    else:
        print("\nError: Could not decode the secret, please check the input shares.")

# Run the prompt
if __name__ == "__main__":
    prompt_for_shares()
