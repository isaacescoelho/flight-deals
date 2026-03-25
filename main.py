#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

from data_manager import DataManager
from notification_manager import NotificationManager
from flight_manager import FlightManager

break_time = "2026-06-15"
number_of_people = 3
origin = "AUS"

data_manager = DataManager()
flight_manager = FlightManager()
notification_manager = NotificationManager()

sheet_info = data_manager.get_sheet_info()

line_num=1

for line in sheet_info:
    line_num+=1

    if line['iataCode'] == '':
        city = line['city']
        iata = flight_manager.get_IATA_code(city)

        data_manager.update_iata(IATA=iata, line=line_num)


for line in sheet_info:
    lowest_price = line['lowestPrice']*number_of_people
    city = line['iataCode']

    info = flight_manager.search_flight_offers_post(origin=origin, destination=city, departure_date=break_time, adults=number_of_people)

    if float(info['price']) < lowest_price:
        notification_manager.send_notification(cost=info['price'], start=info["start"], end=info['end'], start_date=info["time_start"], end_date=info["time_end"])
