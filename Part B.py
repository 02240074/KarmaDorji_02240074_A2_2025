
quick_sort_calls = 0

# Hardcoded data
student_names = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Alice", "John", "Emma", "David", "Sarah", "Mike", "Lisa", "Tom", "Anna", "Peter"]
test_scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59, 76, 85, 48, 93, 71, 89, 57, 80, 69, 95]
book_prices = [450, 230, 678, 125, 890, 345, 567, 234, 789, 123, 456, 678, 321, 543, 210]

def bubble_sort_names(names):
    """Bubble sort implementation for student names"""
    n = len(names)
    names_copy = names.copy()  # Work with copy to preserve original
    for i in range(n):
        for j in range(0, n - i - 1):
            if names_copy[j] > names_copy[j + 1]:
                # Swap names
                names_copy[j], names_copy[j + 1] = names_copy[j + 1], names_copy[j]
    return names_copy
def insertion_sort_scores(scores):
    """Insertion sort implementation for test scores"""
    scores_copy = scores.copy()  # Work with copy to preserve original
    
    for i in range(1, len(scores_copy)):
        key = scores_copy[i]
        j = i - 1
 
        while j >= 0 and key < scores_copy[j]:
            scores_copy[j + 1] = scores_copy[j]
            j -= 1
        

        scores_copy[j + 1] = key
    return scores_copy
def quick_sort_prices(prices):
    """Quick sort implementation for book prices"""
    global quick_sort_calls
    quick_sort_calls += 1
    if len(prices) <= 1:
        return prices 
    pivot = prices[len(prices) // 2]
    left = [x for x in prices if x < pivot]
    middle = [x for x in prices if x == pivot]
    right = [x for x in prices if x > pivot] 
    return quick_sort_prices(left) + middle + quick_sort_prices(right)
def display_top_scores(scores, count=5):
    """Display top N scores"""
    print(f"Top {count} Scores:")
    sorted_scores = sorted(scores, reverse=True)
    for i in range(min(count, len(sorted_scores))):
        print(f"{i+1}. {sorted_scores[i]}")
def display_menu():
    """Display the main menu"""
    print("\n=== Sorting Algorithms Menu ===")
    print("Select a sorting operation (1-4):")
    print("1. Bubble Sort - Sort Student Names")
    print("2. Insertion Sort - Sort Test Scores")
    print("3. Quick Sort - Sort Book Prices")
    print("4. Exit program")

def main():
    """Main program function"""
    global quick_sort_calls
    print("Welcome to the Sorting Program!")
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == '1':
            # Bubble Sort - Student Names
            print(f"Original names: {student_names}")
            print("Performing Bubble Sort...")
            sorted_names = bubble_sort_names(student_names)
            print(f"Sorted names: {sorted_names}")
        elif choice == '2':
            # Insertion Sort - Test Scores
            print(f"Original scores: {test_scores}")
            print("Performing Insertion Sort...")
            sorted_scores = insertion_sort_scores(test_scores)
            print(f"Sorted scores: {sorted_scores}")
            display_top_scores(sorted_scores)   
        elif choice == '3':
            # Quick Sort - Book Prices
            quick_sort_calls = 0  # Reset counter
            print(f"Original prices: {book_prices}")
            print("Performing Quick Sort...")
            sorted_prices = quick_sort_prices(book_prices)
            print(f"Sorted prices: {sorted_prices}")
            print(f"Recursive calls: {quick_sort_calls}")
            
        elif choice == '4':
            # Exit program
            print("Thank you for using the sorting program!")
            break
            
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")
            continue
        
        # Ask if user wants to continue
        continue_choice = input("\nWould you like to perform another sort? (y/n): ").lower()
        if continue_choice != 'y':
            print("Thank you for using the sorting program!")
            break

if __name__ == "__main__":
    main()