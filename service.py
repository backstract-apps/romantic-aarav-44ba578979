from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    name: str = raw_data.name
    email: str = raw_data.email
    hire_date: str = raw_data.hire_date
    dept_id: int = raw_data.dept_id

    record_to_be_added = {
        "name": name,
        "email": email,
        "dept_id": dept_id,
        "hire_date": hire_date,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def post_departments(db: Session, raw_data: schemas.PostDepartments):
    name: str = raw_data.name
    location: str = raw_data.location

    record_to_be_added = {"name": name, "location": location}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_inserted_record": departments_inserted_record},
    }
    return res
