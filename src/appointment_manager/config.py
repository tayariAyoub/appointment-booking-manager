"""Domain configuration for Appointment Booking Manager."""

TITLE = 'Appointment Booking Manager'
PROBLEM = 'Phone and paper bookings cause missed appointments and double-booking.'
TARGET_CUSTOMERS = 'Salons, tutors, therapists, repair shops, and consultants.'
FIELDS = {'appointment_id': 'str', 'customer': 'str', 'date': 'str', 'start_hour': 'float', 'duration_hours': 'float', 'service': 'str', 'price': 'float'}
DERIVED_FIELDS = [{'name': 'end_hour', 'op': 'add', 'fields': ['start_hour', 'duration_hours']}]
KPI_DEFINITIONS = [{'label': 'Booked revenue', 'op': 'sum', 'field': 'price'}, {'label': 'Booked hours', 'op': 'sum', 'field': 'duration_hours'}, {'label': 'Appointments', 'op': 'count'}]
ALERT_RULES = [{'field': 'start_hour', 'op': 'lt', 'value': 7, 'message': 'Appointment is outside normal hours'}]
SAMPLE_RECORDS = [{'appointment_id': 'APT-001', 'customer': 'Julia Braun', 'date': '2026-06-22', 'start_hour': 9, 'duration_hours': 1, 'service': 'Consultation', 'price': 80}, {'appointment_id': 'APT-002', 'customer': 'Noah Klein', 'date': '2026-06-22', 'start_hour': 11, 'duration_hours': 1.5, 'service': 'Repair', 'price': 120}]
