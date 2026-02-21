# Quantum Secure Email Client application
A Flask-based secure email client application that combines Post-Quantum Cryptography (PQC) with AES-GCM authenticated encryption for secure messaging.
## Features
-  User Registration & Login
-  Secure Password Hashing
-  Post-Quantum Key Generation (python-oqs)
-  AES-GCM Authenticated Encryption
-  Encrypted Message Storage
-  Secure Key Management
-  SQLite Database Integration
-  Flask Web Interface
-  Session Handling & Authentication
## Cryptography Used
- **Post-Quantum Cryptography (python-oqs)** – secure key exchange resistant to quantum attacks  
- **AES-GCM** – provides confidentiality, integrity, and authentication  
- **Ed25519** – digital signatures for message authenticity
## Technology Stack
- Python 3.10+
- Flask
- python-oqs
- cryptography
- SQLite
- HTML / CSS / JavaScript
## Installation & Setup
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd "QUANTUM final"

---

**Step 6: How It Works**  
Explain the flow:
```markdown
## How It Works
1. User registers and logs in.  
2. Post-Quantum keys are generated.  
3. When sending a message:
   - A shared key is derived using PQC.  
   - AES-GCM encrypts the message.  
   - The message is signed with Ed25519.  
4. Encrypted message is stored in SQLite.  
5. Receiver decrypts using their private key and verifies the signature.  
## Security Features
- Password hashing  
- Authenticated encryption (AES-GCM)  
- Post-Quantum key exchange  
- Digital signatures (Ed25519)  
- Secure session management  
- No plaintext message storage  
## Project Purpose
This project demonstrates practical implementation of:
- Post-Quantum Cryptography  
- Hybrid Encryption Models  
- Secure Web Application Development  
- Applied Cryptography in Real-World Systems  



