
student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 1007, 1012, 1015, 1018, 1011, 1016, 1013, 1019, 1014, 1020, 1017, 1006]
sorted_scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 88, 90, 92, 95, 98, 99, 100, 85, 87, 89]
def linear_search_student_id(ids, target):
    """
    Perform linear search to find student ID
    Returns position (1-indexed) and comparisons made
    """
    comparisons = 0
    for i in range(len(ids)):
        comparisons += 1
        if ids[i] == target:
            return i + 1, comparisons  # +1 for 1-indexed position
    return -1, comparisons
def binary_search_score(scores, target):
    """
    Perform binary search to find score
    Returns position (1-indexed) and comparisons made
    """
    comparisons = 0
    left = 0
    right = len(scores) - 1
    while left <= right:
        comparisons += 1
        mid = (left + right) // 2
        
        if scores[mid] == target:
            return mid + 1, comparisons  # +1 for 1-indexed position
        elif scores[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1, comparisons

def display_menu():
    """Display the main menu"""
    print("\n=== Searching Algorithms Menu ===")
    print("Select a search operation (1-3):")
    print("1. Linear Search - Find Student ID")
    print("2. Binary Search - Find Score")
    print("3. Exit program")

def main():
    """Main program function"""
    print("Welcome to the Search Program!")
    
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        
        if choice == '1':
            # Linear Search
            print(f"\nSearching in the list: {student_ids}")
            try:
                target_id = int(input("Enter Student ID to search: "))
                position, comparisons = linear_search_student_id(student_ids, target_id)
                if position != -1:
                    print(f"Result: Student ID {target_id} found at position {position}")
                    print(f"Comparisons made: {comparisons}")
                else:
                    print(f"Result: Student ID {target_id} not found")
                    print(f"Comparisons made: {comparisons}")       
            except ValueError:
                print("Please enter a valid number!")    
        elif choice == '2':
            # Binary Search
            print(f"\nSorted scores: {sorted(sorted_scores)}")
            try:
                target_score = int(input("Enter score to search: "))
                sorted_list = sorted(sorted_scores)  # Ensure list is sorted
                position, comparisons = binary_search_score(sorted_list, target_score)
                
                if position != -1:
                    print(f"Result: Score {target_score} found at position {position}")
                    print(f"Comparisons made: {comparisons}")


                else:
                    print(f"Result: Score {target_score} not found")
                    print(f"Comparisons made: {comparisons}")
                    
            except ValueError:
                print("Please enter a valid number!")
                
        elif choice == '3':
            # Exit program
            print("Thank you for using the search program!")
            break
            
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")
            continue
        
        # Ask if user wants to continue
        continue_choice = input("\nWould you like to perform another search? (y/n): ").lower()
        if continue_choice != 'y':
            print("Thank you for using the search program!")
            break

if __name__ == "__main__":
    main()