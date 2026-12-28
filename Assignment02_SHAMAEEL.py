#1
Sample_ID = "SAMPLE_102"
No_Of_Genes_Identified = 245
GC_Content = 48.6
sample_processed = True
Additional_Information = None

print(Sample_ID)
print(type(Sample_ID))
print(No_Of_Genes_Identified)
print(type(No_Of_Genes_Identified))
print(GC_Content)
print(type(GC_Content))
print(sample_processed)
print(type(sample_processed))
print(Additional_Information)
print(type(Additional_Information))

#2
"""a = 15
b = "15"
print(a + 5)
print(b + "5")
print(type(a))
print(type(b))"""

#output = 20
#output = 155
#<class 'int'>
#<class 'str'>
#The results vary due to difference in data types such as integers and strings.
#15 : integer
#"15" : string

#3
sample_id = "DNA_01"
GC_Content = 45.7
print(GC_Content)
print("Sample ID:" + sample_id)

#4
#250: <class 'int'> , whole number
#48.6: <class 'float'> , decimal number
# "DNA_01": <class 'str'> , text
# False: <class 'bool'> , a True/False value
# none: <class 'NoneType'> , the abscence of value
# 3 +4j: <class 'complex'> , imaginary number + real number

#5
complex_no = 3 + 4j
print(complex_no)
print(type(complex_no))
print(complex_no.real)
print(complex_no.imag)

#6
DNA_sequence01 = 120
DNA_sequence02 = 85

total_DNA_sequence = DNA_sequence01 + DNA_sequence02
print(total_DNA_sequence)

difference = DNA_sequence01 - DNA_sequence02
print(difference)

doubled_DNA_sequence = 2* DNA_sequence01 + 2* DNA_sequence02
print(doubled_DNA_sequence)

print(DNA_sequence01 > DNA_sequence02)

#7
x = 10
y = 3
print(x + y * 2)
#output = 16
print((x + y) * 2)
#output = 26
print(x // y)
#output = 3
print(x % y)
#output = 1
print(x ** 2)
#output = 100

# / is used for division including decimal result
# // gives the round off result without decimal
# % gives the remainder as the output

#8
 
gene_length = 1500
gc_content = 52.5
if gene_length > 1000:
    print("Gene length is greater than 1000")

if 40 <= gc_content <= 60:
    print("GC content is within range")

if gene_length > 1000 and 40 <= gc_content <= 60:
    print("Both conditions are true")

#9
gene = "BRCA1"
print("BR" in gene)
#True
print("TP53" in gene)
#False
print("A" not in gene)
#false

#in: it is used to check when a character or a sequence is present in the value of variable and the result is in boolean values.
#not in: is used to check when a character or sequence is NOT present in the value of variable.

#10

a = [10, 20, 30]
b = a
c = [10, 20, 30]
print(a == c)
#output= True
print(a is b)
#output= True
print(a is c)
#output= False

# == is an equality operator a,d Checks whether two variables have the same value.
# "is" is a identity operator and it checks, whether two variables referred to the same value.

#11
GC_Content = 55.5

if GC_Content < 40:
    print("Low GC content")
elif 40 <= GC_Content <= 60:
    print("Moderate GC content")
else: 
    print("High GC content")  

#12
gene_length = 650
GC_Content = 42.5

if gene_length >= 500 and GC_Content >= 40:
    print("Proceed further analysis")
else:
    print("Does not qualify") 

#13
"""temperature = 37
if temperature > 40:
print("High temperature")
elif temperature < 30:
print("Low temperature")
else:
print("Normal temperature")"""

#output: Normal temperature
#the code, executes else condition as the temperature is near above 40° nor below 30° as the first two conditions suggest.

#14
sample_type = "RNA_01"

if sample_type == "RNA_01":
    print("RNA sample selected")
elif sample_type == "DNA_01":
    print("DNA sample selected")
else:
    print("Unknown sample")        

#15
gene_length = 1200
gc_content = 35

if gene_length > 1000:
 if gc_content >= 40:
   print("Suitable sample")
 else:
  print("Long gene, low GC content")
else:
  print("Short gene")

#output: Long gene, low GC content
#In nested conditions, the second if condition is a part of the first if condition and is only run when the first condition is met.

#16
gene = "BIOINFORMATICS"

print(gene[0])
print(gene[-1])
print(gene[0:4])
print(gene[3:7])
print(gene[0:3])
print(len(gene))

#17
#output: GCGT , indices 2, 3, 4 and 5.
#output: ATGC  , no start, so it begins at 0 and stops before 4.
#output: GTAC , starts at 4 and runs to the end.
#output: TAC , starts 3 characters from the end.
#output: CATGCGTA , a step of -1 reads the whole string backwards.

#18
gene = "BRCA1"
print(gene[1:])

#19
sample_name = " dna_sample_01 "

print(sample_name.strip()) #output:dna_sample_01 - spaces at the beginning and at the end will be removed
print(sample_name.upper()) #output: DNA_SAMPLE_01
print(sample_name.lower()) #output: dna_sample_01
print(sample_name.replace("dna", "rna")) #output: rna_sample_01
print(sample_name.count("a")) #output: 2

#trip() not permanently modify the original string because creates a new string,it doesn't modify the original string, as strings are immutable.

#20
sequence = "ATGATGCCATG"

print(sequence.find("CC")) #output: 6 ; find() returns the index where the first occurrence of a substring begins
print(sequence.count("ATG")) #output: 3 ; count() counts the number of occurences of a partiular non-overlapping sequence or character in a variable.
print(sequence.startswith("ATG")) #output: True ; startswith() checks whether a variable starts with a particular sequence.
print(sequence.endswith("ATG")) #output: True ; endswith() checks whether a variable ends with a particular sequence.

#21
genes = ["BRCA1", "TP53", "EGFR", "MYC", "APOE"]

print(genes[1])
print(genes[-1])
print(genes[0:3])
print(genes[3:5])
print(len(genes))

#22
genes = ["BRCA1", "TP53", "EGFR"] 

genes.append("MYC") # append() adds a new item at the end of the list. 
genes.insert(1, "APOE") # insert() adds a new item at a particular index/position in the list.
genes.remove("TP53") # remove() removes the first matching occurence of a value.
removed_gene = genes.pop() # pop() removes and returns item at that index.

print(genes) #output: ['BRCA1', 'APOE', 'EGFR']

print(removed_gene) #output: MYC

#23
numbers = [40, 10, 30, 20]

numbers.sort()
print(numbers) #output: [10, 20 , 30, 40]

numbers.reverse()
print(numbers) #output: [40, 30, 20, 10]

print(numbers.index(30)) #output:1

print(numbers.count(20)) #output:1

#24
"""A list is mutable, meaning its elements can be changed after creation. 
while as, a string is immutable, meaning its characters cannot be changed directly."""

numbers = [10, 20, 30]
numbers.pop()
numbers.append(50)
print(numbers)  # [20, 30, 50]

#This works for a list but gives a TypeError for a string because strings do not support direct character assignment.

#25

genes = ["TP53", "BRCA1", "TP53", "EGFR", "BRCA1"]

print(genes.count("TP53"))
print(genes.index("BRCA1"))

genes.remove("EGFR")
genes.append("MYC")
print(genes)

#26
