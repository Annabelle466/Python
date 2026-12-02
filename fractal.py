def draw_pattern(n):
  if n == 1:
    print("*")
      return
    
    print("*" * n)
    
    draw_pattern(n - 1)

    print("*" * n)

def main():
  drawn_pattern()

if __name__ == "__main__":
    main()
  
