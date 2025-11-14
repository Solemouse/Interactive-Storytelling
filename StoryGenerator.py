from transformers import pipeline

aimodel = pipeline("text-generation", model="gpt2")

prompt = input("Please enter story input: ")

unhingedstory = ""

for _ in range(3):
    continuestory = aimodel(
        prompt,
        num_return_sequences=1,
        pad_token_id=aimodel.tokenizer.eos_token_id)
    unhingedstory += " " + continuestory[0]['generated_text']
    parts = continuestory[0]['generated_text'].split('.')
    if len(parts) > 1:
        prompt = parts[-2].strip()
    else:
        prompt = continuestory[0]['generated_text']

print(f"\nPrompt was: {prompt}\n")
print("Story made:\n")
print(unhingedstory)