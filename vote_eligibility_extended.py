#make user input their age
my_age = int(input('Please list your age:' ))

#next, ask them if they are citizens and had registered to vote 
citizenship = input('Are you a citizen of Tanzania? (yes or no)')
voter_id = input('Did you register for voting and have voter ID? (have or have not)')

#then, lets check their eligibility
if my_age >= 18 and citizenship == 'yes' and voter_id == 'have':
     print('Welcome✅! You are eligible to vote, come to the nearby voting station with your identity card')       
     
elif my_age == 17:
    print('Sorry to dissapoint, you will be eligible to vote next year')     
    
elif my_age == 16:
    print('Oops! Sorry to dissapoint, you have two years left until you are eligible to vote')    
    
elif my_age >= 18 and citizenship == 'yes' and voter_id == 'have not':
      print('Sorry to disappoint but you have to register and have a voter ID first before you are allowed to vote')
    
else:
    print('Sorry kiddo❌, you are too young to vote')    