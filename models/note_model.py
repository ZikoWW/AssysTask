import json
import os
from datetime import datetime
from typing import List, Optional


class Note:
    def __init__(self, id: int, title: str, content: str = "", 
                 created_at: str = None, updated_at: str = None):
        self.id = id
        self.title = title
        self.content = content
        self.created_at = created_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.updated_at = updated_at or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class NoteRepository:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.notes: List[Note] = []
        self.next_id = 1
        self.load_notes()

    def load_notes(self):
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.notes = [Note.from_dict(note_data) for note_data in data]
                    if self.notes:
                        self.next_id = max(note.id for note in self.notes) + 1
            except (json.JSONDecodeError, KeyError):
                self.notes = []

    def save_notes(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump([note.to_dict() for note in self.notes], f, indent=2, ensure_ascii=False)

    def add_note(self, title: str, content: str = "") -> Note:
        note = Note(self.next_id, title, content)
        self.notes.append(note)
        self.next_id += 1
        self.save_notes()
        return note

    def get_all_notes(self) -> List[Note]:
        return sorted(self.notes, key=lambda x: x.updated_at, reverse=True)

    def get_note_by_id(self, note_id: int) -> Optional[Note]:
        for note in self.notes:
            if note.id == note_id:
                return note
        return None

    def update_note(self, note: Note):
        note.updated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for i, existing_note in enumerate(self.notes):
            if existing_note.id == note.id:
                self.notes[i] = note
                self.save_notes()
                break

    def delete_note(self, note_id: int):
        self.notes = [note for note in self.notes if note.id != note_id]
        self.save_notes()
