import traceback

#Task 1
try:
    with open('diary.txt', 'a') as file:
        first_prompt = True
        while True:
            if first_prompt:
                diary_entry = input("What happened today? ")
            else:
                diary_entry = input("What else? ")
            first_prompt = False
            file.write(diary_entry + "\n")
            if diary_entry == "done for now":
                break
except Exception as e:
   trace_back = traceback.extract_tb(e.__traceback__)
   stack_trace = list()
   for trace in trace_back:
      stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
   print(f"Exception type: {type(e).__name__}")
   message = str(e)
   if message:
      print(f"Exception message: {message}")
   print(f"Stack trace: {stack_trace}")

   #Task 2
   