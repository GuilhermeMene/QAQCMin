"""
Standards endpoint file
"""

import os

import psycopg
from fastapi import APIRouter, Depends, HTTPException
from psycopg.rows import dict_row
from pydantic import BaseModel, Field

from auth import get_current_user

router = APIRouter(prefix="/standards", tags=["standards"])
DATABASE_URL = os.environ["DATABASE_URL"]


class StandardValue(BaseModel):
    standard_name: str = Field(min_length=1)
    analyte: str = Field(min_length=1)
    unit: str = Field(min_length=1)
    mean: float
    stdev: float = Field(gt=0)
    model_config = {"str_strip_whitespace": True}


@router.get("")
def list_standards(user: dict = Depends(get_current_user)):
    """
    Get method to list all standards 
    """
    
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        return conn.execute(
            "SELECT standard_name, analyte, unit, mean::float8, stdev::float8 "
            "FROM standard_values ORDER BY standard_name, analyte").fetchall()


@router.put("")
def save_standards(rows: list[StandardValue], user: dict = Depends(get_current_user)):
        """
        Update method to save all standards 
        """        
    if user["role"] == "viewer":
        raise HTTPException(403, "Viewers cannot edit standards")
    try:
        # replaces the whole table in one transaction
        with psycopg.connect(DATABASE_URL) as conn, conn.cursor() as cur:
            cur.execute("DELETE FROM standard_values")
            cur.executemany(
                "INSERT INTO standard_values (standard_name, analyte, unit, mean, stdev) "
                "VALUES (%s, %s, %s, %s, %s)",
                [(r.standard_name.strip(), r.analyte.strip(), r.unit.strip(),
                  r.mean, r.stdev) for r in rows])
    except psycopg.errors.UniqueViolation:
        raise HTTPException(409, "Duplicate standard, analyte and unit")
    return {"saved": len(rows)}