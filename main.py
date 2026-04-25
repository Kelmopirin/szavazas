from dotenv import load_dotenv
from agents.citizen import Citizen
from agents.campaigner import Campaigner

load_dotenv()

# Inicializáljuk a kampányost és a polgárt egy rendszerüzenettel és egy üres memóriával
with open("campaigner/campaiger_role.txt", encoding='utf-8') as f:
    campaigner_role_prompt = f.read()
with open("campaigner/campaigner_system.txt", encoding='utf-8') as f:
    campaigner_system_prompt = f.read()
with open("citizens/citizen1/citizen_role.txt", encoding='utf-8') as f:
    citizen_role_prompt = f.read()
with open("citizens/citizen1/citizen_system.txt", encoding='utf-8') as f:
    citizen_system_prompt = f.read()



campaigner = Campaigner(campaigner_role_prompt+"\n\n"+campaigner_system_prompt)
citizen = Citizen(citizen_role_prompt+"\n\n"+citizen_system_prompt)
policy = campaigner.present_your_policy()
print(policy)
citizen.update_memory("A kampányosod bemutatta a politikáját:\n[POLICY]: " + policy)
print("\n\nMemória:\n" + citizen.memory)
