### Github Actions Testing 🤖

I built this repo to learn how the following features work:

- [Github Actions](https://github.com/features/actions)
- [Github Secrets](https://docs.github.com/en/actions/concepts/security/secrets)
- [NTFY notifications](https://docs.ntfy.sh/)

<hr>

The action is triggered manually within the repo Actions tab.

It executes ntfy.py which retrieves my `NTFY_TOPIC` secret from the repo secrets (or .env file when running locally).

It then formats a notification based on the ntfy documentation, and sends it via http POST

Any devices subscribed to the topic will receive the notification. All action logs can be viewed from the repo.
