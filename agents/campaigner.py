from .ai import chat_with_ai

class Campaigner:
    def __init__(self,system_prompt,memory="Még nincs memória."):
        self.system_content = system_prompt
        self.memory = memory
    def update_memory(self,new_info):
        prompt = "[MEMORY UPDATE]:\n\n" + "[MEMORY]:\n" + self.memory + "\n\n[NEW INFO]:\n" +  new_info
        updated_memory = chat_with_ai(self.system_content, prompt)
        self.memory = updated_memory
    def answer_question(self,question):
        prompt = "A következő memóriád alapján válaszolj:\n\n[MEMORY]:\n" + self.memory + "\n\n[QUESTION]:\n" + question
        answer = chat_with_ai(self.system_content, prompt)
        self.update_memory("Kaptál egy új kérdést és megválaszoltad:\n[QUESTION]: " + question + "\n[ANSWER]: " + answer)
        return answer
    def debate(self,topic, opponent, opponent_statment):
        prompt = "[START DEBATE]\n\n" + "[OPPONENT]: " + opponent + "\n\n[TOPIC]:\n" + topic + "\n\n[MEMORY]:\n" + self.memory + "\n\n[STATEMENT]:\n" + opponent_statment
        debate = chat_with_ai(self.system_content, prompt)
        self.update_memory("Vitázol a következő témában:\n[TOPIC]: " + topic +"[OPPONENT STATEMENT]: " + opponent_statment + "\n[YOUR DEBATE]: " + debate)
        return debate
    def present_your_policy(self):
        prompt = "[PRESENT POLICY]:\n\n[MEMORY]:\n" + self.memory
        policy = chat_with_ai(self.system_content, prompt)
        self.update_memory("Bemutattad a politikádat:\n[POLICY]: " + policy)
        return policy