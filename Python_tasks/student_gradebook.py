def gradebook(records, name, score):
    records.append({'name': name, 'score': score})
def get_grade(record):
    score = int(record['score'])
    if 90 <= score <= 100:
        return  'A'
    elif 80 <= score <= 89 :
        return 'B'
    elif 70 <= score <= 79:
        return  'C'
    elif 60 <= score <= 69:
        return 'D'
    elif 50 <= score <= 59:
        return 'Pass'
    elif 0 <= score <= 49:
        return 'F'
    else:
        return 'Invalid score'
def list_students_grades(records):
    for record in records:
        print(f'Name: {record["name"]}, Score: {record["score"]}, Grade: {get_grade(record)}')
def avg_score(records):
   return sum(map(lambda record: int(record['score']), records))/ len(records)
def filter_passed(records, score):
    return filter(lambda record: int(record['score']) >= score, records)

def main():
    records = []
    while True:
        print('\n Choose a number:')
        print("1. Add student's record")
        print('2. List of students and their grades')
        print("3. Average students' score")
        print("4. List of students who passed given score")
        print('5. Exit')


        choice = input('Enter choice: ')
        if choice == '1':
            name = input("Enter student's name: ")
            score = input('Enter score: ')
            gradebook(records, name, score)
        elif choice == '2':
            list_students_grades(records)
        elif choice == '3':
            print('Average score is: ', round(avg_score(records), 2))
        elif choice == '4':
            score = int(input('Enter score to filter by: '))

            print(f'\nThese are the students who got {score} and above: ')
            filter_by = filter_passed(records, score)
            list_students_grades(filter_by)
        elif choice == '5':
            break
main()
