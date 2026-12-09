# Digit Rhythm Inspector

## Introduction

Digit Rhythm Inspector is a Python-based number analysis program that examines the individual digits of a user-entered positive integer. It calculates basic numerical properties, identifies repeated digits, and analyses the sequence of digits to recognise different numerical patterns.

## Problem Statement

Write a Python program that accepts a positive integer as input and performs the following operations:

### 1. Digit Sum
Calculate the sum of all individual digits of the given number.

### 2. Even and Odd Digit Count
Count the total number of even digits and odd digits present in the number.

### 3. Repeated Digits
Identify all digits that occur more than once in the given number. Each repeated digit must appear only once in the final result.

### 4. Digit Pattern Classification
Analyse the digits from left to right and classify the number into exactly one of the following categories:

- **SINGLE:** The number contains exactly one digit.
- **CONSTANT:** All digits in the number are identical.
- **INCREASING:** Every digit is strictly greater than the digit immediately before it. Equal consecutive digits are not allowed.
- **DECREASING:** Every digit is strictly smaller than the digit immediately before it. Equal consecutive digits are not allowed.
- **ALTERNATING:** The direction of comparison between consecutive digits alternates between increasing and decreasing, or decreasing and increasing.
- **MIXED:** The number does not satisfy any of the above patterns.

## Expected Output

Display the analysis results in a structured format containing:

- `digit_sum`
- `even_count`
- `odd_count`
- `repeated_digits`
- `pattern`

## Example

**Input:**
```text
5831
```

**Output:**
```python
{
    'digit_sum': 17,
    'even_count': 0,
    'odd_count': 4,
    'repeated_digits': [],
    'pattern': 'MIXED'
}
```

## Language

Python