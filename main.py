import time

print("Typing Rhythm Analyzer")
print("Type the sentence below, pressing ENTER after each word.\n")
sentence = "typing rhythm reveals human behavior"
print(f"Sentence: \"{sentence}\"")
print("Press ENTER after EACH word.\n")

words = sentence.split()
times = []

input("Press ENTER to start...")

for word in words:
    start = time.time()
    typed = input(f"Type word '{word}': ")
    end = time.time()

    if typed.strip().lower() != word:
        print(" Incorrect word. Analysis may be affected.")

    times.append(end - start)

intervals = [times[i+1] - times[i] for i in range(len(times)-1)]

avg = sum(intervals) / len(intervals)
variance = sum((i - avg) ** 2 for i in intervals) / len(intervals)

print("\n Typing Rhythm Analysis")
print("---")
print(f"Intervals between words : {[round(i, 2) for i in intervals]}")
print(f"Average Interval : {avg:.2f}s")
print(f"Rhythm Variance : {variance:.4f}")

if variance < 0.05:
    print(" Rhythm Type: Very steady (high consistency).")
elif variance < 0.15:
    print(" Rhythm Type: Moderately steady.")
else:
    print(" Rhythm Type: Bursty / irregular typing.")