

def merge_files(files, result_name):
    files_info = []

    for file_name in files:
        with open(file_name, encoding="utf-8") as f:
            lines = f.readlines()

        file_info = {
            'file_name': file_name,
            'lines_count': len(lines),
            'lines': lines,
        }
        files_info.append(file_info)

    files_info.sort(key=lambda k: k['lines_count'])

    with open(result_name, 'w', encoding="utf-8") as result_file:
        for f in files_info:
            result_file.write(f['file_name'] + '\n')
            result_file.write(str(f['lines_count']) + '\n')

            for line in f['lines']:
                result_file.write(line)

            result_file.write('\n')
            result_file.write('\n')


files = [
    'Files/1.txt',
    'Files/2.txt',
    'Files/3.txt'
]
merge_files(files, 'Files/result.txt')