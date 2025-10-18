from fastapi import FastAPI, UploadFile, Form
from algosdk.v2client import algod
from algosdk import transaction, account, mnemonic
import hashlib, base64, json

app = FastAPI()

ALGOD_ADDR = "https://testnet-api.algonode.cloud"
ALGOD_TOKEN = ""
ALGOD_CLIENT = algod.AlgodClient(ALGOD_TOKEN, ALGOD_ADDR)
APP_ID = 123456  # replace with your deployed app_id

@app.post("/register_tutor")
async def register_tutor(
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    subject: str = Form(...),
    price: int = Form(...),
    cert_file: UploadFile = None,
    mnemonic_phrase: str = Form(...)
):
    private_key = mnemonic.to_private_key(mnemonic_phrase)
    sender_addr = account.address_from_private_key(private_key)

    cert_bytes = await cert_file.read()
    cert_hash = hashlib.sha256(cert_bytes).hexdigest().encode()

    sp = ALGOD_CLIENT.suggested_params()
    app_args = [
        b"register_tutor",
        name.encode(), email.encode(), phone.encode(),
        subject.encode(), cert_hash, price.to_bytes(8, "big")
    ]
    txn = transaction.ApplicationNoOpTxn(sender_addr, sp, APP_ID, app_args)
    stx = txn.sign(private_key)
    txid = ALGOD_CLIENT.send_transaction(stx)
    transaction.wait_for_confirmation(ALGOD_CLIENT, txid, 4)

    return {"message": f"Tutor {name} registered", "txid": txid}

@app.post("/register_student")
async def register_student(username: str = Form(...), mnemonic_phrase: str = Form(...)):
    private_key = mnemonic.to_private_key(mnemonic_phrase)
    sender_addr = account.address_from_private_key(private_key)
    sp = ALGOD_CLIENT.suggested_params()
    app_args = [b"register_student", username.encode()]
    txn = transaction.ApplicationNoOpTxn(sender_addr, sp, APP_ID, app_args)
    stx = txn.sign(private_key)
    txid = ALGOD_CLIENT.send_transaction(stx)
    transaction.wait_for_confirmation(ALGOD_CLIENT, txid, 4)
    return {"message": f"Student {username} registered", "txid": txid}
