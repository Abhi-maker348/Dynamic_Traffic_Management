class AIController:

    def choose_signal(self, traffic_data, ambulance_road):

        if ambulance_road:
            return ambulance_road

        max_traffic_road = max(
            traffic_data,
            key=traffic_data.get
        )

        return max_traffic_road