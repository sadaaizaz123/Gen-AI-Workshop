from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory('.', 'test.html')

def get_response(user):
    user = user.lower()

    if "hello" in user:
        return "Hi there!"
    elif "how are you" in user:
        return "I'm fine, thanks!"
    elif "bye" in user:
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message")

    response = get_response(user_message)

    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/")
def home():
    return send_from_directory('.','test.html')

def get_response(user):
    user = user.lower()

@app.route("/chat", methods=["POST"])

def chat():
    data = request.json
    user_message = data.get("message")
    response = get_response(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    print("Chatbot is running! Visit http://127.0.0.1:5000 in your browser")
    print("Serving test.html file")
    app.run(debug = True)
    
def chatbot():
    print("Hello! I'm a chatbot. How can I assist you today?")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("Chatbot: Goodbye! Have a great day!")
            break
        elif "how are you" in user_input.lower():
            print("Chatbot: I'm doing well, thank you for asking!")
        elif "what is your name" in user_input.lower():
            print("Chatbot: I'm a chatbot created to assist you.")
        elif "help" in user_input.lower():
            print("Chatbot: I can answer your questions and have a conversation with you. Just ask me anything!")
        elif "what is the weather" in user_input.lower():
            print("Chatbot: I'm sorry, I don't have access to real-time weather information.")
        elif "book a room" in user_input.lower():
            print("Chatbot: I can help you with that. Please provide me with the details of your booking.")
        elif "room availability" in user_input.lower():
            print("Chatbot: I can check the availability for you. Please provide me with the dates and room type.")
        elif "cancel a booking" in user_input.lower():
            print("Chatbot: I can assist you with canceling your booking. Please provide me with your booking details.")
        elif "change a booking" in user_input.lower():
            print("Chatbot: I can help you with that. Please provide me with the details of your current booking and the changes you would like to make.")
        elif "what are your hours" in user_input.lower():
            print("Chatbot: I'm available 24/7 to assist you.")
        elif "what services do you offer" in user_input.lower():
            print("Chatbot: I can assist you with booking rooms, checking availability, canceling bookings, and providing information about our services.")
        elif "what is your return policy" in user_input.lower():
            print("Chatbot: Our return policy allows you to cancel your booking up to 24 hours before the check-in date for a full refund.")
        elif "do you have any promotions" in user_input.lower():
            print("Chatbot: Yes, we currently have a promotion for 20% off on all room bookings made this month.")
        elif "can you recommend a room" in user_input.lower():
            print("Chatbot: Sure! Based on your preferences, I would recommend our Deluxe Room which offers a comfortable stay with great amenities.")
        elif "what is the price of a room" in user_input.lower():
            print("Chatbot: The price of our rooms varies depending on the type and availability. Please provide me with the details of the room you are interested in for a more accurate price.")
        elif "do you have any special offers" in user_input.lower():
            print("Chatbot: Yes, we currently have a special offer for a free breakfast with every room booking made this week.")
        elif "what is your cancellation policy" in user_input.lower():
            print("Chatbot: Our cancellation policy allows you to cancel your booking up to 24 hours before the check-in date for a full refund.")
        elif "can you help me with my booking" in user_input.lower():
            print("Chatbot: Of course! Please provide me with the details of your booking and how I can assist you.") 
        elif "what is your check-in time" in user_input.lower():
            print("Chatbot: Our check-in time is from 3:00 PM to 10:00 PM.")
        elif "what is your check-out time" in user_input.lower():
            print("Chatbot: Our check-out time is until 11:00 AM.")
        elif "do you have any amenities" in user_input.lower():
            print("Chatbot: Yes, we offer a variety of amenities including free Wi-Fi, a fitness center, and a swimming pool.")
        elif "what is your address" in user_input.lower():
            print("Chatbot: Our address is 123 Main Street, Anytown, USA.")
        elif "what is your phone number" in user_input.lower():
            print("Chatbot: You can reach us at (123) 456-7890.")
        elif "what is your email" in user_input.lower():
            print("Chatbot: You can contact us at info@hotel.com.")
        elif "do you have any reviews" in user_input.lower():
            print("Chatbot: Yes, we have many positive reviews from our customers. You can check them out on our website.")
        elif "what is your website" in user_input.lower():
            print("Chatbot: Our website is www.hotel.com.")
        elif "do you have any loyalty program" in user_input.lower():
            print("Chatbot: Yes, we have a loyalty program that rewards our customers with points for every booking. You can redeem these points for discounts on future bookings.")
        elif "what is your privacy policy" in user_input.lower():
            print("Chatbot: Our privacy policy ensures that your personal information is protected and not shared with third parties without your consent.")
        elif "what is your terms of service" in user_input.lower():
            print("Chatbot: Our terms of service outline the rules and regulations for using our services. You can find them on our website.")
        elif "do you have any job openings" in user_input.lower():
            print("Chatbot: Yes, we currently have job openings for front desk staff and housekeeping. You can apply on our website.")
        elif "what is your company culture" in user_input.lower():
            print("Chatbot: Our company culture is focused on providing excellent customer service and creating a positive work environment for our employees.")
        elif "what is your mission statement" in user_input.lower():
            print("Chatbot: Our mission is to provide our customers with a comfortable and enjoyable stay while delivering exceptional service.")
        elif "what is your vision statement" in user_input.lower():
            print("Chatbot: Our vision is to be the leading hotel in the industry, known for our outstanding service and commitment to customer satisfaction.")
        else:            
            print("Chatbot: I'm sorry, I didn't understand that. Can you please rephrase your question or ask something else?")
chatbot()