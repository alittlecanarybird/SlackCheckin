import slackweb
import os

def send_message_to_slack(message: str, username: str, slack_endpoint: str, channel: str, icon: str):
    try:
        print(message, flush=True)
        slack = slackweb.Slack(url=slack_endpoint)
        slack.notify(text=message, channel=channel, username=username, icon_emoji=icon)
    except Exception as e:
        print('Failed to send message to slack:', str(message), str(e), flush=True)

def check_in():
    username = os.getenv('MY_ID', 'no_name')
    slack_endpoint = os.getenv('SLACK_ENDPOINT')
    message = "I'm alive"
    channel = "#logs"
    icon = ":flipper:"
    send_message_to_slack(message=message, username=username, slack_endpoint=slack_endpoint, channel=channel, icon=icon)

if __name__ == '__main__':
    check_in()