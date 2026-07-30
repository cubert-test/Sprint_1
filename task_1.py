time_string = '1h 45m,360s,25m,30m 120s,2h 60s'
time_values = time_string.split(',')
total_minutes = 0

for value in time_values:
    value = value.replace(' ', '')

    minutes_in_value = 0

    if 'h' in value:
        h_index = value.find('h')
        hours = int(value[:h_index])
        minutes_in_value += hours * 60

    if 'm' in value:
        m_index = value.find('m')
        start = m_index - 1
        while start >= 0 and value[start].isdigit():
            start -= 1
        minutes = int(value[start + 1:m_index])
        minutes_in_value += minutes

    if 's' in value:
        s_index = value.find('s')
        start = s_index - 1
        while start >= 0 and value[start].isdigit():
            start -= 1
        seconds = int(value[start + 1:s_index])
        minutes_in_value += seconds // 60  # Переводим секунды в минуты

    total_minutes += minutes_in_value

print(total_minutes)