from fastapi import APIRouter, Depends

from app.schemas.entry import EntryCreate, EntryDelete, EntryUpdate
from app.services.entry import EntryService, get_entry_service

router = APIRouter()


@router.post("/entry")
async def create_entry(
    entry_in: EntryCreate, service: EntryService = Depends(get_entry_service)
):
    result = await service.create_entry(entry_in)
    return result


@router.get("/entries")
async def read_entries(service: EntryService = Depends(get_entry_service)):
    result = await service.read_entries()
    return result


@router.get("/entry/{id}")
async def read_entry(id: int, service: EntryService = Depends(get_entry_service)):
    result = await service.read_entry(id)
    return result


@router.patch("/entry")
async def update_entry(
    entry_in: EntryUpdate, service: EntryService = Depends(get_entry_service)
):
    result = await service.update_entry(entry_in)
    return result


@router.delete("/entry")
async def delete_entry(
    entry_in: EntryDelete, service: EntryService = Depends(get_entry_service)
):
    result = await service.delete_entry(entry_in)
    return result
