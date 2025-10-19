# StudyChain: The World's First Decentralized Tutoring Platform

StudyChain revolutionizes online tutoring by leveraging Algorand's fast, low-cost blockchain to create a fully decentralized platform. Tutors and students use crypto wallets as secure accounts, with smart contracts handling tutor verification, reputation building, decentralized search (linked to verifiable contact details), and escrowed payments for lessons—ensuring students pay upfront but tutors release funds only after successful sessions. Built for trust and efficiency, it empowers tutors with transparent promotion and gives students access to reliable educators without intermediaries, all while minimizing fees via Algorand's ASA standards.

This project satisfies hackathon point 7 by integrating Algorand smart contracts for core functionalities: tutor verification and reputation scoring (storing hashed documents and on-chain endorsements), decentralized storage of tutor profiles (subjects, prices, contacts) and student usernames, and automated escrow for bookings. This ensures tamper-proof, verifiable interactions that align with Algorand's focus on scalable, eco-friendly DeFi applications.

Key tech stack: Python AlgoKit for smart contract development and deployment, FastAPI for on-chain server interactions, Flask for off-chain client-server logic, and raw HTML/CSS/JavaScript for the frontend.

Target audience: Tutors seeking secure, low-fee promotion and reputation building; students needing a reliable way to discover and book verified educators globally.


![Screenshot 1 Placeholder](assets/screenshot1.png)  
![Screenshot 2 Placeholder](assets/screenshot2.png)  
![Screenshot 3 Placeholder](assets/screenshot3.png) 
![Screenshot 4 Placeholder](assets/screenshot4.png) 

---

## 🛠 Smart Contract: `StudyChainCore.teal` (Built with PyTeal)

### Purpose:
A single, modular smart contract that manages the entire platform lifecycle: tutor onboarding/verification, profile storage for decentralized search, reputation tracking, and secure escrow bookings. All components are integrated efficiently within one deployment for simplicity and low overhead on Algorand.

### Key Functions (High-Level):
- **Tutor Onboarding and Verification**: Allows tutors to register with their wallet, submit hashed verification documents (e.g., credentials), and store profile details like subjects taught, hourly rates, and hashed contact info. Supports re-verification by matching provided hashes against stored ones, ensuring ongoing trust without full re-submissions.
- **Decentralized Search and Profiles**: Enables students to query tutors by subject, reputation, or price filters directly from on-chain state, pulling verifiable details for discovery.
- **Reputation Building**: Permits verified students to award reputation tokens (as ASAs) post-lesson, aggregating scores to boost tutor visibility and credibility.
- **Escrow and Booking**: Handles lesson payments where students lock funds pre-session; tutors confirm completion to release payouts, with options for cancellations and minimal fees.

### Security:
- Documents and contacts are **hashed off-chain** (SHA-256) before storage—no sensitive data on-chain, preventing exposure.
- Wallet-based authentication ensures unique actions; built-in validations (e.g., string length limits, amount checks) guard against common attacks like overflows or spam.
- Escrow logic requires multi-party confirmation, leveraging Algorand's atomic transactions for safe, reversible flows.

### Scalability:
- Compact TEAL design under 4KB total; optimized for Algorand's sub-second finality and low fees, supporting high-volume interactions like searches and bookings.
- Uses global/local state efficiently for profiles and reputations; ASAs for tokens allow seamless wallet integration without heavy computation.

---

## 🔒 Key Security Features

- **Hashed Verification**: Tutor documents and contacts are hashed—no plaintext exposure, enabling secure re-verification without re-uploading.
- **Wallet Auth & Single-Use**: All actions tied to unique wallets; escrows enforce one payment per booking to avoid duplicates.
- **Validation Everywhere**: Size limits, address checks, and overflow protections in every function; audited for common TEAL vulnerabilities.
- **Decentralized & Trustless**: No central server holds funds—Algorand's transparency ensures auditable reputations and payments.

---

## 🔗 System Interaction Flow

1. **Tutor Signup**: Tutor connects wallet, submits hashed docs and profile (subjects, prices, contact) via frontend—stored on-chain.
2. **Student Signup**: Student creates wallet account and optional username (stored hashed for privacy).
3. **Tutor Discovery**: Student searches decentralized platform (queries on-chain state for profiles and reputations) to find verified tutors by subject/reputation.
4. **Lesson Booking & Escrow**: Student selects tutor, locks payment in the contract pre-lesson.
5. **Post-Lesson Completion**: Tutor confirms session; funds release automatically. Student optionally awards reputation tokens.
6. **Reputation Boost**: Tokens update tutor profile, improving future search rankings—creating a self-sustaining ecosystem.

Demo Video: [Watch the live demo ](https://streamable.com/y4zgms)

---

## ✅ Final Summary

StudyChain delivers a secure, efficient decentralized tutoring ecosystem on Algorand, where a unified smart contract ensures verified tutors, transparent reputations, and fraud-proof escrows—all with negligible fees and instant settlements. By storing only hashes and essentials on-chain, it scales globally while prioritizing user privacy. This architecture not only meets but exceeds hackathon goals for innovative DeFi applications, fostering education in Web3.

