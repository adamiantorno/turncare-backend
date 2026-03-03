import pusher


def initialize_pusher_client():

  # get keys from rishi
    pusher_client = pusher.Pusher(
      app_id=None, # get keys from rishi
      key=None, # get keys from rishi
      secret=None, # get keys from rishi
      cluster='us2',
      ssl=True
    )
    return pusher_client


def send_alert(message):
    client = initialize_pusher_client()
    client.trigger('my-channel', 'alert-event', {'message': message})




