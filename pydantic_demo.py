from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student(BaseModel):

    name : str = 'nitish'
    age : Optional[int] = None
    email : EmailStr
    cgpa : float = Field(gt=5,le=8,description='cgpa of a student')

new_student={'email':'abc@gmail.com','cgpa':'7.5'}

student=Student(**new_student)

print(student)

student_dict=dict(student)
print(type(student_dict))

student_json=student.model_dump_json()
print(type(student_json))