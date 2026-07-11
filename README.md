 AI Fortune Teller : GenLayer Intelligent Contract

A fun on-chain fortune teller built for the GenLayer testnet. Users ask a 
question, and the contract uses an LLM (via GenLayer's Intelligent Contract 
framework) to generate a mystical Yes/No/Maybe/Later answer along with a 
playful reason, all reaching consensus across validators using GenLayer's 
Equivalence Principle.

 How it works :
ask_fortune(question) : sends the question to an LLM, gets a strict 
  Yes/No/Maybe/Later answer (validated with strict equality) and a creative 
  mystical reason (validated with comparative equivalence, since wording varies).
get_last_question(), get_last_answer(), get_last_reason() reads the 
  latest fortune.

Built with Python using GenLayer's gl.Contract framework.
