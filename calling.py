auth_id = 'xxxxx'
auth_token = 'xxxx'

import plivo

client = plivo.RestClient(auth_id, auth_token)

response = client.calls.create(
    from_='xxxx',
    to_='xxxxx',    
    answer_url='https://unusual-moonscape-festive.ngrok-free.dev/answer',
    answer_method='GET'
)

print(response)


