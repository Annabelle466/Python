def is_palindrome(text):
  remove = " "
  for char in text:
    if char.insalnum():
      remove += char.lower()

  if len(clean) <= 1:
    return True

  if remove[0] != remove[-1]:
    return False

  return is_palindrome(remove[1:-1]

