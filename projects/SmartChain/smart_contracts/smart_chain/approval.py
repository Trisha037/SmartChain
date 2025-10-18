# smart_contracts/smart_chain/contract.py
from pyteal import *

# This is your main Algorand smart contract for the tutoring platform.
# It stores all data on-chain using boxes — no database needed.

def approval():
    op = Txn.application_args[0]

    # ---------------------------
    # Tutor registration
    # ---------------------------
    @Subroutine(TealType.none)
    def register_tutor():
        # Args: name, email, phone, subject, cert_hash, price
        Assert(Txn.application_args.length() == Int(7))
        tutor_key = Concat(Bytes("tutor_"), Txn.sender())
        name = Txn.application_args[1]
        email = Txn.application_args[2]
        phone = Txn.application_args[3]
        subject = Txn.application_args[4]
        cert_hash = Txn.application_args[5]
        price = Btoi(Txn.application_args[6])

        # Pack tutor data as bytes (delimited by |)
        data = Concat(
            name, Bytes("|"), email, Bytes("|"), phone, Bytes("|"),
            subject, Bytes("|"), cert_hash, Bytes("|"), Itob(price),
            Bytes("|slots:[]|rating:0")
        )
        App.box_put(tutor_key, data)

    # ---------------------------
    # Student registration
    # ---------------------------
    @Subroutine(TealType.none)
    def register_student():
        # Args: username
        Assert(Txn.application_args.length() == Int(2))
        student_key = Concat(Bytes("student_"), Txn.sender())
        username = Txn.application_args[1]
        App.box_put(student_key, username)

    # ---------------------------
    # Tutor adds available slots
    # ---------------------------
    @Subroutine(TealType.none)
    def add_slot():
        # Args: tutor_addr, slot_str
        Assert(Txn.application_args.length() == Int(3))
        tutor_key = Concat(Bytes("tutor_"), Txn.application_args[1])
        slot = Txn.application_args[2]
        tutor_box = App.box_get(tutor_key)
        Assert(tutor_box.hasValue())
        new_data = Concat(tutor_box.value(), Bytes(","), slot)
        App.box_put(tutor_key, new_data)

    # ---------------------------
    # Student books a session
    # ---------------------------
    @Subroutine(TealType.none)
    def book_session():
        # Args: tutor_addr, slot, amount
        Assert(Global.group_size() == Int(2))
        tutor_addr = Txn.application_args[1]
        slot = Txn.application_args[2]
        tutor_key = Concat(Bytes("tutor_"), tutor_addr)
        tutor_box = App.box_get(tutor_key)
        Assert(tutor_box.hasValue())

        # Validate payment
        Assert(Gtxn[1].type_enum() == TxnType.Payment)
        Assert(Gtxn[1].receiver() == tutor_addr)

        # Record booking on-chain
        booking_key = Concat(Bytes("booking_"), Txn.sender(), Bytes("_"), tutor_addr, Bytes("_"), slot)
        data = Concat(Bytes("confirmed|"), tutor_addr, Bytes("|"), Txn.sender(), Bytes("|"), slot)
        App.box_put(booking_key, data)

    # ---------------------------
    # Student rates a tutor
    # ---------------------------
    @Subroutine(TealType.none)
    def rate_tutor():
        # Args: tutor_addr, stars
        Assert(Txn.application_args.length() == Int(3))
        tutor_addr = Txn.application_args[1]
        stars = Btoi(Txn.application_args[2])
        tutor_key = Concat(Bytes("tutor_"), tutor_addr)
        tutor_box = App.box_get(tutor_key)
        Assert(tutor_box.hasValue())
        # Append rating info
        new_data = Concat(tutor_box.value(), Bytes("|rate:"), Itob(stars))
        App.box_put(tutor_key, new_data)

    # ---------------------------
    # Handle incoming transactions
    # ------------------


