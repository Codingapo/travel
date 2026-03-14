import requests
import time
import random

def simulate_booking():
    url = 'http://localhost:5000/api/dalani/webhook'
    
    destinations = ['Paris', 'Tokyo', 'New York', 'London', 'Dubai', 'Bali', 'Rome', 'Sydney']
    customers = ['Alice Smith', 'Bob Johnson', 'Charlie Brown', 'Diana Prince', 'Edward Norton']
    
    booking_id = f"DAL-{random.randint(10000, 99999)}"
    customer = random.choice(customers)
    dest = random.choice(destinations)
    amount = random.uniform(1000, 5000)
    
    payload = {
        'booking_id': booking_id,
        'customer_name': customer,
        'destination': dest,
        'amount': amount,
        'status': 'confirmed'
    }
    
    print(f"Dalani sending booking: {booking_id} for {customer} to {dest}...")
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            print(f"Success: {response.json()['message']}")
        else:
            print(f"Failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    print("Starting Dalani Booking Simulation...")
    # Simulate 5 bookings
    for _ in range(5):
        simulate_booking()
        time.sleep(2)
    print("Simulation complete.")
