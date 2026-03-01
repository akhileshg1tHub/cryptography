import os 
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import serialization,hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding


#----------AES-GCM------------#

def aes_demo():
    print(f"----- AES Demo -----")
    key = AESGCM.generate_key(bit_length = 256) #will generate 256 bit key
    aes = AESGCM(key)
    nonce = os.urandom(12)#create random nonce likea unique id for this encryption

    plaintext = b"hello Sushil,AES encryption demo protocol!!!"
    ad = b"lab-context"

    ciphertext = aes.encrypt(nonce, plaintext, ad)
    decrypted = aes.decrypt(nonce, ciphertext, ad)

    print(f"\n--AES-GCM--")
    print(f"key (keep secret): ",key.hex())
    print(f"nonce (unique pert encrytion):",nonce.hex())
    print("ciphertext:",ciphertext.hex())
    print("decrypted:", decrypted.decode())
    

##-------------RSA-OAEP---------------
def rsa_demo():
    #generate a key pair(public + private)
    print(f"----RSA Demo----")
    p_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = p_key.public_key()

    #encrypt a short msgusing public key
    msg = b"RSA encryption demo message"
    ciphertext = public_key.encrypt(msg,padding.OAEP(mgf = padding.MGF1(algorithm =hashes.SHA256()),algorithm = hashes.SHA256(),label = None,
    ),
    )

    #decrypt using private key

    plaintext = p_key.decrypt(ciphertext,padding.OAEP(mgf = padding.MGF1(algorithm = hashes.SHA256()),
    algorithm = hashes.SHA256(),
    label = None,),
    )
    print("\n RSA-OAEP")
    print("ciphertext:",ciphertext.hex()[:60],"...")
    print("decrypted :",plaintext.decode())




#----------------sha-256---------------- (hashing)
def sha_demo():
    data = b"SHA-256 hashing demo"
    digest = hashlib.sha256(data).hexdigest()
    print("\n SHA-256")
    print("digest:",digest)

#----------Run all---------
if __name__ == "__main__":
    aes_demo()
    rsa_demo()
    sha_demo()