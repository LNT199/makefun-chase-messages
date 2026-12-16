import os

ENTRY = """CHASE LIST + SEND-READY MESSAGES (Google Sheets)
Invoices: A Customer | B Invoice | C Due | D Amount | E Paid? (Y/N); today in F1. Paste in G1 — spills overdue unpaid invoices, oldest first, each with a message to send as-is:
=LET(c,A2:A201,i,B2:B201,d,C2:C201,a,D2:D201,p,E2:E201,t,F1,r=SORT(FILTER({c,i,d,a,t-d},(d<>"")*(d<t)*(UPPER(p)<>"Y")),5,FALSE),m=MAP(INDEX(r,,1),INDEX(r,,2),INDEX(r,,3),INDEX(r,,4),INDEX(r,,5),LAMBDA(n,v,dd,x,k,"Hi "&n&", invoice "&v&" for $"&TEXT(x,"#,##0.00")&" was due "&TEXT(dd,"d mmm")&" ("&k&" days ago) — could you check payment today?")),VSTACK({"Customer","Invoice","Due","Amount","Days overdue","Send this"},HSTACK(r,m),{"TOTAL OWED","","",SUM(INDEX(r,,4)),"",""}))
Example: Acme | INV-104 | 2 Dec | 480 | N -> 14 days overdue, message ready to email.
Proof: mark a row Paid=Y — it leaves the list; TOTAL OWED must match =SUMIFS(D2:D201,E2:E201,"<>Y",C2:C201,"<"&F1) to the cent.
No pivot, no helper columns: oldest debt first, words already written."""


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    return os.path.join(os.getcwd(), "output")


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
