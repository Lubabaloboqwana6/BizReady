class Business:
    def __init__(
        self,
        business_name,
        owner_name,
        category,
        location,
        is_registered
    ):
        self.business_name = business_name
        self.owner_name = owner_name
        self.category = category
        self.location = location
        self.is_registered = is_registered