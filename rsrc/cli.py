import argparse
import sys
from datetime import datetime

from .db import (
    init_db,
    add_task,       
    list_tasks,
    delete_task,
    clear_all_task
)

def handle_add(args:argparse.Namespace)->None:
    task = add_task(args.title, args.description)
    print(f"[+] Task added with ID: {task.id} and Title: {task.title}")

def handle_list(args:argparse.Namespace)->None:
    tasks = list_tasks()
    if not tasks:
        print("No tasks. Either ultra productive or nothing to do!")
        return
    
    print("\nYour Tasks:\n")
    for t in tasks:
        created = t.created_at.strftime("%Y-%m-%d %H:%M")
        print(f"[{t.id}] {t.title}")
        if t.description:
            print(f"    {t.description}")
        print(f"    Created At: {created}")
    print("")

def handle_delete(args:argparse.Namespace)->None:
    ok = delete_task(args.id)
    if ok:
        print(f"[✓] Task with ID {args.id} deleted.")
    else:
        print(f"[x] No task found with ID {args.id}.")

def handle_clear(args:argparse.Namespace)->None:
    deleted=clear_all_task()
    print(f"[!] Cleared {deleted} tasks.")

def build_parser()->argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog = 'task',
        description = 'A simple CLI Task Tracker with SQLite backend.'
    )

    subparsers = parser.add_subparsers(dest='command', required=True)

    #add command
    p_add = subparsers.add_parser("add", help="Add a new task")
    p_add.add_argument("title",type=str, help="Title of the task")
    p_add.add_argument(
        "-d", "--description",
        type=str,
        help="Description (optional) of the task",
        default=None
    )
    p_add.set_defaults(func=handle_add)

    #list command
    p_list = subparsers.add_parser("list",help="List all tasks")
    p_list.set_defaults(func=handle_list)

    #done command
    p_done = subparsers.add_parser("done",help="Mark a task as done (delete)")
    p_done.add_argument("id", type=int, help="ID of the task")
    p_done.set_defaults(func=handle_delete)

    #clear command
    p_clear = subparsers.add_parser("clear", help="clear all tasks")
    p_clear.set_defaults(func=handle_clear)

    return parser

def main(argv=None)->None:
    if argv is None:
        argv = sys.argv[1:]

    init_db()
    parser = build_parser()
    args = parser.parse_args(argv)
    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()
