# sample_path = 'input/sample.txt'
# sample_file = open(sample_path, 'r')

# # sample_content = sample_file.read()
# # print(sample_content)
# # line = sample_file.readline()
# # while line:
# #     print(line)
# #     line = sample_file.readline()

# sample_line = sample_file.readlines()
# print(sample_line)

# sample_file.close 



write_pathn= 'output/sample_write.txt'
write_file = open(write_pathn, 'w')

write_file.write('hello word \n')
write_file.write('bonjour le monde')


write_file.close

append_path = 'output/sample_append.txt'
append_file = open(append_path, 'a')

append_file.write('hello world \n')
append_file.write('bonjour le monde \n')


append_file.close