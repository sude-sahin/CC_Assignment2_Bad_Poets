import gzip
import json
from langdetect import detect

input_file_path = "gutenberg-poetry-v001.ndjson.gz"
output_file_path = "extracted_poetry_lines.txt"

LIMIT = 10_000
number_of_lines = 0
skipped = 0

with gzip.open(input_file_path, 'rt', encoding='utf-8') as f_in:
    with open(output_file_path, 'w', encoding='utf-8') as f_out:     
        for line_string in f_in:
            try:
                clean_line_string = line_string.strip()
                data_dict = json.loads(clean_line_string)
                poetry_line:str = data_dict.get('s')                
                language = detect(poetry_line)
            except:
                skipped += 1
                continue
            
            # Filter out unuseful lines
            filter = [
                language != 'en',
                len(poetry_line) < 5,
                len(poetry_line) > 30,
                poetry_line.isupper(),
                not poetry_line[-1].isalpha()
            ]
            if any(filter):
                skipped += 1
                continue # skip this line
            
            # print(poetry_line)
            f_out.write(poetry_line + '\n')
            number_of_lines += 1

            if number_of_lines % 200 == 0:
                print(f"Saved lines: {number_of_lines}")
            if number_of_lines == LIMIT:
                break
    
print("-" * 30)
print(f"Output saved to: {output_file_path}")
print("Number of saved lines:  ", number_of_lines)                
print("Number of skipped lines:", skipped)                

