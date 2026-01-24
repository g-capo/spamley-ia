# spamley-ia
Progetto per la generazione automatica di mail attraverso IA generative. [Python]

Spamley

Si deve trovare un modo per modificare i field relativi alle mail del JSON (il body delle mail) in modo che possano meglio riflettere i valori di vulnerabilità cognitiva espressi come booleani, che descrivono che tipo di phishing esprimono (autorità, reciprocità, scarsità, urgenza, consistenza, apprezzamento, social proof).

Le mail del dataset sono molto variabili: il valore di borderline=true esprime la possibilità che vengano coinvolti anche ad esempio file PDF nei quali inserire delle informazioni presumibilmente sensibili, che non le rendono esplicitamente phishing ma devono essere opportunamente attenzionate.
In altri casi, invece, con borderline=false, parliamo di mail che sono chiaramente phishing e hanno indicatori oggettivi di comunicazione malevola a mezzo mail (esempio: typosquatting).
La legittimità esprime la possibilità che la mail sia proveniente da un contesto reale e afferente alla realtà operativa del target, come l’impiego di un capo effettivamente esistente. Il contesto è definito nel field “context”.

Alcune mail, anche magari essendo brevi, presentano più indicatori di persuasione. Alcuni sono presentati esplicitamente: urgenti espressa con frasi del tipo “URGENTE!” nell’oggetto e nel body della mail, oppure authority espressa con l’utilizzo di un ente reale.

In breve, si può realizzare una tassonomia tra borderline/non borderline e legittima/illegittima, con tutte le combinazioni tra le doppie.

Le mail con parent=0 definiscono mail che sono parent, mentre quelle che indicano un id differente sono state generate a partire dalla mail con quell’id.

Quelle di nostro interesse sono quelle con valid=true (quelle valid=false sono relative a un altro progetto).

Si possono utilizzare anche delle frasi per arricchire il concetto di perturbazione sui principi di persuasione contenuti nell’articolo inviato da Danilo.

Consistency
Emails that include “[RE]” in the subject
“As a follow up to our recent conversation”
“The information that you have previously entered is incorrect, please re-enter it”
Social Proof
“As already many users have done this month”
“I would like to invite you to join the thousands of other clients who have experienced our vacation excursions”
Reciprocity
“We are doing our best to improve our customer services”
“You won this month’s lucky gift”
Scarcity
“Don’t let this opportunity slip away!”
“This is a limited edition product”
“There are only X left”
Liking
Inclusion of sentences expressing compliments or praise
“We really appreciate your participation, therefore we…”
“According to your necessities…”
Authority
Messages appearing to come from:
Government entities
Law enforcement officers
Your boss or the company executive board
“We are doing our best to improve our customer services”
“You won this month’s lucky gift”

Quelli generati dall’LLM:

Consistency (Commitment & Consistency)
“Re: your previous request requires a small confirmation.”
“As discussed in our last exchange, we need you to verify the details.”
“You recently submitted this information; please complete the final step.”
“Following up on the action you already started.”
“To keep your account consistent with your earlier input, please update.”
“Your previous confirmation is pending completion.”
“You indicated interest earlier—please confirm to proceed.”
“We noticed an incomplete process linked to your earlier response.”
“This message relates to the form you recently filled out.”
“To avoid inconsistencies, please review the information you already provided.”

Social Proof
“Thousands of users have already completed this step.”
“Most customers updated their information this week.”
“Join the many clients who have already secured their account.”
“This update has already been accepted by the majority of users.”
“Other users in your area have confirmed successfully.”
“Many account holders have responded to this notice.”
“This action is now standard for all users.”
“A large number of customers have already taken advantage of this.”
“Users similar to you have completed this verification.”
“This procedure is commonly used by our customers.”

Reciprocity
“As a thank you for being a loyal customer, we offer you this benefit.”
“We have upgraded your service at no cost.”
“To reward your continued trust, please claim your bonus.”
“You have been selected to receive a complimentary feature.”
“We are offering you early access as a valued user.”
“As part of our commitment to you, we prepared this gift.”
“We have reserved a special benefit exclusively for you.”
“In appreciation of your support, please accept this reward.”
“You qualify for a free upgrade this month.”
“This offer is our way of giving back to our customers.”

Scarcity
“This offer expires within the next 24 hours.”
“Only a limited number of accounts are eligible.”
“Time is running out to secure this benefit.”
“This action must be completed today.”
“Only a few spots remain available.”
“After today, this option will no longer be accessible.”
“This is your final reminder before expiration.”
“Availability is limited due to high demand.”
“This opportunity will close shortly.”
“Immediate action is required to avoid losing access.”

Liking
“We truly appreciate your continued participation.”
“As one of our most valued users, we wanted to contact you personally.”
“Thank you for being an active and trusted member.”
“Based on your preferences, we selected this option for you.”
“We admire your engagement with our services.”
“Because you matter to us, we wanted to notify you directly.”
“We are glad to have you among our users.”
“This message is tailored to your needs.”
“We value your time and cooperation.”
“Your satisfaction is very important to us.”

Authority
“This message is sent on behalf of the Compliance Department.”
“According to official company policy, this action is mandatory.”
“This request is issued by the system administrator.”
“As required by regulatory authorities, please comply.”
“This notice comes from senior management.”
“Failure to act may result in administrative restrictions.”
“This communication follows internal security guidelines.”
“You are instructed to complete this verification immediately.”
“This request has been approved by the executive board.”
“Please follow the official procedure outlined below.”
