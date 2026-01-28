#test_students_api.py
import json

import pytest
from playwright.sync_api import Playwright

STUDENT_API_URL="http://localhost:9000/student/"
HEADERS={'Content-type':'application/json'}
STUDENT_ID='101'

class TestStudentAPI:
    @pytest.fixture(scope="class",autouse=True)
    def setup_playwright_context(self,playwright:Playwright):
        global request_context
        request_context=playwright.request.new_context(base_url=STUDENT_API_URL,extra_http_headers=HEADERS)
        yield
        request_context.dispose()

    def test_get_students(self):
        response=request_context.get(url="list")
        student_list=response.json()
        print("\nStudents:")
        
        # for student in student_list:
        #     print(f"{student["firstName"]}  {student["lastName"]} ")
        for i in range (len(student_list)):
            print(f"{i+1} - {student_list[i]["firstName"]} {student_list[i]["lastName"]}")

        assert response.status==200


    def test_post_students(self):
        my_courses=["Python","Java","Playwright"]
        student_data={"firstName":"Saed","lastName":"Jaber","email":"kuku2@gmail.com"
            ,"programme":"Some Enginner","courses":my_courses}
        response=request_context.post(url="",data=student_data)
        created_student=response.json()
        print(json.dumps(created_student,indent=2))
        assert response.status==201

    def test_put_students(self):
        my_courses = ["Python", "Java", "Playwright"]
        updated_student_data = {"firstName": "Saed", "lastName": "Jaber", "email": "kuku2@gmail.com"
            , "programme": "QA Automation", "courses": my_courses}
        response = request_context.put(url=STUDENT_ID, data=updated_student_data)
        updated_student = response.json()
        print(json.dumps(updated_student, indent=2))
        assert response.status == 200

    def test_delete_students(self):
        response=request_context.delete(url=STUDENT_ID)
        print(response)
        assert response.status==204

