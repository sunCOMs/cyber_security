import sys

# print(str(sys.copyright))
# print(sys.version)
# p = "dkdkdkdkd"
# sys.stdout.write("I'm the best")
# sys.stderr.write("RED ERROR")
# print(sys.argv)
# print(sys.getsizeof(p))

# p = sys.argv
# print('Hello', p[1], 'You are', p[2],'years old and you are', p[3])

arguement = sys.argv[1:]

# if len(arguement) != 1:
#     sys.stderr.write(f"1 Argumented expected, {len(arguement)} provided")
#     sys.exit()
# else:
#     sys.stdout.write("I can consider you\n")
#     if int(arguement[0]) >= 50:
#         sys.stdout.write("AHH You are old keh!")

# def func1(file):
#     print("This is function1")
#     print(file)

# def func2(file):
#     print("TThis is function2")
#     print(file)

# if len(arguement) != 2:
#     print(f"ERROR: 2 Arguement expected, {len(arguement)} provided")
#     sys.exit()
# option = arguement[0]
# filename = arguement[1]
# if option == 'f':
#     func1(filename)
# elif option == 's':
#     func2(filename)
# else:
#     print("Error:; option not available!")



#### ARGPARSE 
import argparse

parser =  argparse.ArgumentParser(description='CORNIX PARSER')


parser.add_argument('-fn', '--fnum', required= True, type=float, metavar='', help='THE FIRST NUMBER')
parser.add_argument('-sn', '--snum', required= True, type=float, metavar='', help='THE SECOND NUMBER')
parser.add_argument('-o', '--operation', required= True, type=str, metavar='', help='THE OPERATION + or -')
group = parser.add_mutually_exclusive_group()
group.add_argument('-q', '--quiet', action='store_true', help='THE QUIET SOLVING')
group.add_argument('-v', '--verbose', action='store_true', help='THE VERBOSE SOLVING')

args = parser.parse_args()

def add(f,s):
    return f+s
def substract(f,s):
    return f-s
if args.operation == '+':
    float(args.fnum)
    float(args.snum)
    if args.quiet:
        print(f"QUIET RESULT: {add(args.fnum,args.snum)}")
    elif args.verbose:
        print(f"VERBOSE RESULT: {add(args.fnum,args.snum)}")
    else:
        print(f"Result: {add(args.fnum,args.snum)}")

elif args.operation == '-':
    if args.quiet:
        print(f"QUIET RESULT: {substract(args.fnum,args.snum)}")
    elif args.verbose:
        print(f"VERBOSE RESULT: {substract(args.fnum,args.snum)}")
    else:
        print(f"Result: {substract(args.fnum,args.snum)}")
else:
    print("Invalid Operation use + or -\n Use -h for help")
