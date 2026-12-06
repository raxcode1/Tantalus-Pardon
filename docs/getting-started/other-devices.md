# Use it from your phone and other devices

The app runs on **your computer**, and your data stays there. To open it from your phone,
tablet or another laptop, at home or away, you connect those devices to your computer through
**Tailscale**: a free, private, encrypted network between *your own* devices.

```mermaid
flowchart LR
    P["Phone, tablet or laptop<br/>(anywhere)"] -- "Tailscale<br/>(private, encrypted)" --> C["Your computer"]
    C --> A["Tantalus-Pardon app"] --> D[("Your data<br/>(stays here)")]
```

!!! info "Why not just a website?"
    The app needs a running Python program to do its calculations. GitHub Pages can only host
    fixed files such as this documentation, not running programs. Putting the app on a public
    server would also mean storing your receipts with a third party. Tailscale gives you access
    from anywhere while the data never leaves your computer. See
    [ADR 008](../decisions/008-remote-access-tailscale.md) for the options that were compared.

**What you need:** the app installed on your computer ([Installation](installation.md)), and
the computer switched on and connected to the internet whenever you want to use the app.

## One-time setup

### 1. Install Tailscale on your computer

1. Download Tailscale from <https://tailscale.com/download> and install it.
2. Sign in when asked. Use any account you like (Google, Microsoft, GitHub, email…), but
   remember which one: every device must use **the same account**.

### 2. Install Tailscale on your phone and other devices

1. Install the **Tailscale** app from the App Store or Google Play (or from
   <https://tailscale.com/download> on other computers).
2. Sign in with **the same account** as in step 1, and switch the connection on.

### 3. Share the app with your devices

Open a terminal on your computer (on Windows: **PowerShell**) and run:

```bash
tailscale serve --bg 8501
```

- The first time, Tailscale may show a link asking you to **enable HTTPS certificates** for
  your network. Open it, approve, and run the command again.
- The command prints the address of your app, in this form:
  `https://<computer-name>.<your-network-name>.ts.net`. **Save this address** on your phone,
  for example as a bookmark or a home-screen shortcut.
- `--bg` keeps the sharing switched on, including after a restart, until you turn it off.

!!! warning "Use `serve`, never `funnel`"
    `tailscale serve` shares the app only with devices signed in to *your* Tailscale account.
    `tailscale funnel` would publish it to the whole internet. Never use `funnel` for this app.

## Every time you want to use it

1. **Start the app** on your computer: double-click `scripts\start-app.cmd` in the project
   folder, or run it from a terminal. Leave its window open, because closing it stops the app.
2. On your phone, make sure Tailscale is **connected**, then open your saved
   `https://….ts.net` address.

On the computer itself you can keep using <http://localhost:8501>.

## Optional: start automatically

=== "Windows"

    So that the app is always ready after you log in:

    1. Press ++win+r++, type `shell:startup` and press ++enter++. A folder opens.
    2. Right-click inside it, choose **New → Shortcut**, and browse to `scripts\start-app.cmd`
       in the project folder.
    3. Optionally, open the shortcut's **Properties** and set **Run** to **Minimized**.

    To stop starting it automatically, delete the shortcut from that folder.

Also make sure the computer doesn't go to sleep while you need it: on Windows, go to **Settings
→ System → Power** and set sleep to **Never** when plugged in.

## Check, pause or remove the sharing

| To… | Run |
|---|---|
| See what is being shared, and the address | `tailscale serve status` |
| Stop sharing completely | `tailscale serve reset` |

You can also remove a lost phone from your network in the Tailscale admin console
(<https://login.tailscale.com/admin/machines>).

## Troubleshooting

The address doesn't open on the phone
:   Check that (1) the computer is on and awake, (2) the app window is open, (3) Tailscale is
    **connected** on both devices with the **same account**, and (4) `tailscale serve status`
    on the computer still lists port 8501. On iPhone, if the name can't be found, open the
    Tailscale app and turn on **Use Tailscale DNS**.

The page opens but stays blank or keeps "connecting"
:   The app uses a live connection (WebSocket) to update the page. Note what you see and report
    it as an issue: this is the first thing to check on a new setup.

It works on the computer but not through Tailscale
:   Run `tailscale serve reset` and then `tailscale serve --bg 8501` again.

## Is this safe?

- Only devices signed in to **your** Tailscale account can reach the app, and the connection
  is encrypted end to end.
- The app itself listens **only on your computer** (`localhost`), so other people on the same
  Wi-Fi, for example in a café, can't reach it. Tailscale passes your devices' requests to it
  locally.
- Your data stays in the local database file. Tailscale carries the traffic but doesn't store
  your data.
- Streamlit's usage statistics (telemetry) are switched off in `.streamlit/config.toml`.

!!! note "Other people's devices"
    Volunteer households in the validation experiment run **their own** copy of the app on their
    own computer (README §13). Don't invite other people into your Tailscale network for this.
