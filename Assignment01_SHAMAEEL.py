#1
plate1 = 30
plate2 = 25
if plate1 + plate2 > 50:
 print("Count is above 50")
else:
 print("Count is 50 or below")

#Answer: Count is above 50

#2
total_samples = 14
if total_samples % 4 == 0:
 print("No samples remain")
else:
 print("Some samples remain")

#Answer: Some samples remain

#3
ph_value = 7
if ph_value < 7:
 print("Acidic")
elif ph_value == 7:
 print("Neutral")
else:
 print("Alkaline")

#Answer: Neutral

#4
sample_processed = True
data_available = False
if sample_processed and data_available:
 print("Ready")
else:
 print("Not ready")

#Answer: Not ready


#5
dna_sequence = "ATGCGTAC"
if "GGG" not in dna_sequence:
 print("Pattern absent")
else:
 print("Pattern present")

#Answer: Pattern absent

#6
'''A laboratory has 35 colonies on one plate and 40 on another. Calculate the total and display “High count”
if the total is greater than 60. Otherwise, display “Count is 60 or below.” '''

plate1 = 35
plate2 = 40
total_colonies = plate1 + plate2
print(total_colonies)

if total_colonies > 60:
    print('High count')
else:
    print('Count is below 60 or below')   

#7
''' Check a pH value and display “Acidic” if it is below 7, “Neutral” if equal to 7, and “Alkaline” if above 7.'''

pH_value = 8.2
if pH_value < 7:
    print('Acidic')
elif pH_value == 7:
   print('Neutral') 
elif pH_value > 7:
   print('Alkaline')

#8
''' A laboratory requires at least 50 samples. Display “Target reached” if sample_count is at least 50;
otherwise, display “More samples needed.” '''

sample_ready = 47
if sample_ready >= 50:
    print('Target reached')
else:
    print('More samples needed')

#9
'''A sample is ready only if it has been processed and its data are available. Create two Boolean variables
and use and to display the appropriate message. '''

sample_processed = True
data_available = False
if sample_processed and data_available:
    print('Sample is ready')
else:
    print('Sample is not ready')

#10 
'''Check whether the DNA sequence "ATGCGTAC" contains "CGT" using in.'''

DNA_sequence = "ATGCGTAC"
print("CGT" in DNA_sequence)   

#11
''' Check whether "AAA" is absent from the DNA sequence "ATGCGTAC" using not in.'''

DNA_sequence =  "ATGCGTAC"
print("AAA" not in DNA_sequence)

#12
''' A sample has quality score 88 and concentration 25. Display “Suitable” if quality is at least 90 and
concentration at least 20; otherwise, display “Not suitable.” '''

quality_score = 88
concentration = 25
if quality_score >= 90 and concentration >= 20:
    print('Suitable')
else:
    print('Not suitable')

#13
''' A plate initially has 28 colonies. Another count adds 12. Use += to update the total, then check whether
the total is at least 40.'''

plateA = 28
plateA += 12
print(plateA >= 40)

#14
'''There are 27 samples, with 5 samples per group. Use // to calculate complete groups. Display “At least
5 groups” if the number is at least 5; otherwise, display “Fewer than 5 groups.”'''

samples_prepared = 27
samples_per_group = 5
group = samples_prepared//samples_per_group
print(group)

if group >= 5:
    print('At least 5 groups')
else:
    print('Fewer than 5 groups')    

#15
''' A sample count starts at 20. Use -= to subtract 6. Then check whether the updated count is less than
15.'''   

sample_count = 20
sample_count -= 6
print(sample_count <15)
     
#16
'''A value starts at 3. Use **= to raise it to the power of 2. Then check whether the result equals 9.'''

value = 3
value **= 2
print(value == 9)

#17
'''17. A sample is ready if either DNA data or RNA data are available. Use or to write the conditional
statement.'''

DNA_data_available = True
RNA_data_available = False
if DNA_data_available or RNA_data_available:
    print("Sample is ready")
else:
    print("Sample is not ready")

#18
''' Use a Boolean variable and not to display “Testing required” when sample_tested is False.'''

sample_tested = False
if not sample_tested:
    print("Testing required")

#19
'''A sample meets the example criteria if quality is at least 90 and concentration at least 20. Write an
if–else statement and test quality = 85 and concentration = 25.'''

sample_quality =85
concentration = 25
if sample_quality >= 90 and concentration >=20 :
    print("criteria met")
else:
    print("unmet criteria")

#20
''' Write an if–elif–else statement for colony count: below 50 displays “Low”; 50 through 100 inclusive
displays “Moderate”; above 100 displays “High.”'''

colony_count = 106
if colony_count < 50:
    print('Low')
elif colony_count >=50 and colony_count <=100:
    print("Moderate")
else:
    print("High")

#21
'''ph_value = 6
if ph_value < 7
   print("Acidic")'''

ph_value = 6
if ph_value < 7:
    print("Acidic")

#22
'''sample_count = 50
if sample_count = 50:
print("Target reached")'''

sample_count = 50
if sample_count == 50:
    print("Target reached")

#23
'''sample_processed = True
if sample_processed:
print("Sample processed")'''

sample_processed = True
if sample_processed:
    print("Sample processed")

#24
'''Explain why this code prints both “Neutral” and “No result found” when ph_value is 7. Rewrite it using if,
elif, and else.
ph_value = 7
if ph_value < 7:
   print("Acidic")
if ph_value == 7:
   print("Neutral")
if ph_value > 7:
   print("Alkaline")
else:
   print("No result found")''' 

print("""Answer:The result prints both Neutral and No result found because first it satisfies the condition ph_value == 7.
Then the else belongs to the if directly above it, and since that condition is not satisfied,
it also prints "No result found".""")

ph_value = 7
if ph_value < 7:
    print("Acidic")
elif ph_value == 7:
    print("Neutral")
elif ph_value > 7:
    print("Alkaline")
else:
    print("No result found")

#25
'''Check whether "ATG" is present in dna_sequence. Display “Pattern found” or “Pattern not found.” Then
modify the program to check for "GGG".'''

DNA_sequence = "TACGATCGATGC"
if "ATG" in DNA_sequence:
    print("Pattern found")
else:
    print("Pattern not found")

if "GGG" in DNA_sequence:
    print("Pattern found")
else:
        print("Pattern not found")
    
#26 
'''Use nested if statements: only check pH if a sample has been processed. If processed, display “Sample
is acidic” when pH is below 7, otherwise “Sample is neutral or alkaline.” If not processed, display “Sample
has not been processed."'''

sample_processed = True
pH_value = 4.4
if sample_processed:
    if pH_value < 7:
        print("Sample is acidic")
    else: 
        print("Sample is neutral or alkaline")
else:
    print("Sample has not been processed")

#27
'''A laboratory has 46 samples and groups of 4. Use % to check whether any samples remain. Display the
appropriate message.'''

sample_count = 46
samples_per_group = 4
groups = sample_count / samples_per_group 
samples_remaining = sample_count % samples_per_group
print(samples_remaining)

if samples_remaining == 0 :
    print("No samples remaining")
else:
    print("Samples remaining")

#28
'''Create a program using at least one comparison operator and one logical operator to decide whether a
sample meets two criteria of your choice. State the conditions you used.'''

ratio_260_280 = 1.8
ratio_260_230 = 2.0
if ratio_260_280 ==  1.8 and 2.2 >= ratio_260_230 >= 2.0:
    print("DNA is pure")
else:
    print("contamination present")
#in spectrophotometer the purity ratios at 1.8 and 2.0 shows DNA purity, and if they ratios are higher or lower, R.N.A or phenol contamination.
#The A260/A280 ratio should be equal to 1.8.
#The A260/A230 ratio should lie between 2.0 and 2.2.




