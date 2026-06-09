"""
عنوان : مديريت کارمندان  يک شرکت کوچک
"""

company = {
    "name": "CodeYar",
    "employees": [
        {"name": "Sara", "role": "backend", "hours":38, "skills": ["python", "django"]},
        {"name": "Ali", "role": "frontend", "hours":35, "skills": ["react", "css"]},
        {"name": "Reza", "role": "backend", "hours":42, "skills": ["python", "fastapi"]},
        {"name": "Neda", "role": "manager", "hours":40, "skills": ["leadership", "scrum"]}
        ]
}

"""چاپ اسم شرکت"""
print(company['name'])

"""چاپ ساعت کاري رضا"""
print(company['employees'][2]['hours'])

"""چاپ دومين مهارت سارا"""
print(company['employees'][0]['skills'][1])

"""اضافه کردن يک کارمند جديد به اسم حسين با نقش بک اند و ساعت کاري 37 و مهارتهاي پايتون  و گيت"""
add_employe = company['employees'].append({
    "name": "Hossein", "role": "backend", "hours":37, "skills": ["python", "git"]
    })
print(company)

"""اضافه کن به مهارت هاي علي tailwind"""
company['employees'][1]['skills'].append({"tailwind"})
print(company['employees'][1]['skills'])

"""ساختن يک ليست از اسم کارمندان"""
names = [
    company['employees'][0]['name'],
    company['employees'][1]['name'],
    company['employees'][2]['name'],
    company['employees'][3]['name']
    ]
print(names)

"""چاپ متن:
    شرکت (اسم شرکت) داراي (اين تعداد) کارمند است
"""
print(f"company {company['name']} has {len(company['employees'])} employees")
