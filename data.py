ORDER_DATA = {
    "firstName": "Test",
    "lastName": "Courier",
    "address": "Moscow, Test street, 1",
    "metroStation": 4,
    "phone": "+7 800 555-35-35",
    "rentTime": 2,
    "deliveryDate": "2027-01-10",
    "comment": "API test",
}

ORDER_DATA_BLACK = {**ORDER_DATA, "color": ["BLACK"]}
ORDER_DATA_GREY = {**ORDER_DATA, "color": ["GREY"]}
ORDER_DATA_BOTH_COLORS = {**ORDER_DATA, "color": ["BLACK", "GREY"]}

