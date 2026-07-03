'''
Given: Three positive integers k, m, and n, representing a population containing k+m+n organisms: k
 individuals are homozygous dominant for a factor, m
 are heterozygous, and n
 are homozygous recessive.

Return: The probability that two randomly selected mating organisms will produce an individual possessing a dominant allele (and thus displaying the dominant phenotype). Assume that any two organisms can mate.

6 possible pairs
kk, km. kn, mn, kk, mm, nn

step one:
open file read contents

step two:
calculate all pairings given the number of each org

step three
count the dominant outcomes and divide by total outcomes

step 4 
return the result of step three

'''
#step one
def file_reader(filename):
    with open ("rosalind_iprb.txt", "r") as file:
        k, m, n = map(int, file.read().split())
    return k, m, n

#step two
def pairing_maker(k,m,n):
    total = k + m + n
    total_pairs = (total*(total-1))/2
    return total_pairs

#step 3
def probability_calculator(k,m,n,total_pairs):
    '''
    create two counters
    kk = 100% dom 0% recess
    km = 100% dom 0% recess
    kn = 100% dom 0% recess
    mm = 75% dom 25% recess
    mn = 50% dom 50% recess
    nn = 0% dom 100% recess
    '''
    dom = k*(k-1)/2 + k*m + k*n + 0.75*m*(m-1)/2 + 0.5*m*n
    return dom/total_pairs

def main():
    k, m, n = file_reader("rosalind_iprb.txt")
    total_pairs = pairing_maker(k, m, n)
    probability = probability_calculator(k, m, n, total_pairs)
    print(probability)

main()