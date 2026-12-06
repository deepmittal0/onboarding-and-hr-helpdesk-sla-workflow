import argparse
from datetime import date
def status(due: date,completed: date|None,as_of: date) -> dict:
    end=completed or as_of
    days=max(0,(end-due).days)
    return {"days_late":days,"state":("completed_late" if days else "completed_on_time") if completed else ("overdue" if days else "open")}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("due",type=date.fromisoformat);p.add_argument("as_of",type=date.fromisoformat);p.add_argument("--completed",type=date.fromisoformat)
    a=p.parse_args();print(status(a.due,a.completed,a.as_of))
if __name__=="__main__": main()
