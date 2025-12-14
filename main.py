import os
from dotenv import load_dotenv
from fastapi import FastAPI,HTTPException, WebSocketException
from pydantic import BaseModel,Field
from typing import List,Optional
from enum import IntEnum

api=FastAPI()

class Priority(IntEnum):
    LOW=3
    MEDIUM=2
    HIGH=1

class TodoBase(BaseModel):
    todo_name:str=Field(...,min_length=3,max_length=512,description='name of the todo item')
    todo_description:str=Field(...,min_length=3,max_length=512,description='description of the todo item')
    priority:Priority=Field(default=Priority.LOW,description='Priority of the todo item')

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    todo_id:int=Field(...,description='Unique Identifier for the todo item')

class TodoUpdate(TodoBase):
    todo_name:str=Field(...,min_length=3,max_length=512,description='name of the todo item')
    todo_description:str=Field(...,min_length=3,max_length=512,description='description of the todo item')
    priority:Priority=Field(default=Priority.LOW,description='Priority of the todo item')

all_todo=[
    Todo(todo_id=1,todo_name='Study',todo_description='GotoStudy',priority=Priority.HIGH),
    Todo(todo_id=2,todo_name='Workk',todo_description='GotoWorkk',priority=Priority.MEDIUM),
    Todo(todo_id=3,todo_name='Sleep',todo_description='GotoSleep',priority=Priority.MEDIUM)
]

@api.get('/')
def index():
    return {'message':'Hello World'}

@api.get('/todos',response_model=List[Todo])
def get_todos(first_n:int=None):
    return all_todo[:first_n] if first_n else all_todo

@api.get('/todos/{todo_id}',response_model=Todo)
def get_todo(todo_id:int):
    for todo in all_todo:
        if todo.todo_id==todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Item not found")

@api.post('/todos/',response_model=Todo)
def post_todoitem(todo:dict):
    #new_todo={
    #    'todo_id':max(todo['todo_id'] for todo in all_todo) +1,
    #    'todo_name':todo['todo_name'],
    #    'todo_description':todo['todo_description']
    #}
    new_todo=Todo(todo_id=max(todo.todo_id for todo in all_todo) +1, todo_name=todo['todo_name'],todo_description=todo['todo_description'])
    all_todo.append(new_todo)
    return new_todo

@api.put('/todos/',response_model=Todo)
def update_todo(todo:dict):
    for i in range(len(all_todo)):
        if all_todo[i].todo_id==todo['todo_id']:
            all_todo[i].todo_name=todo['todo_name']
            all_todo[i].todo_description=todo['todo_description']
            all_todo[i].priority=Priority.LOW
            return todo
    
    raise HTTPException(status_code=404, detail="Item not found")

@api.delete('/todos/{todo_id}',response_model=Todo)
def delete_todo(todo_id:int):
    for i in range(len(all_todo)):
        if all_todo[i].todo_id==todo_id:
            deleted=all_todo.pop(i)
            return deleted
    raise HTTPException(status_code=404, detail="Item not found")