# Reference

## Settings

Each site has its own settings, under **Settings → Cookie consent**.

![The Cookie consent settings in the Wagtail admin: who sees the banner, the categories shown and the start of the wording](images/admin-settings.jpg)

| Setting | Default | What it does |
|---|---|---|
| Show the banner to | Everyone | **Everyone:** each visitor gets the banner on their first visit. **No one:** the banner and the Cookie settings link are off. |
| Categories shown: Analytics | On | When on, visitors choose whether to allow analytics cookies. |
| Categories shown: Marketing | On | When on, visitors choose whether to allow marketing cookies, such as those of embedded videos and ads. |
| Title | Blank | The banner's title. Blank means the default, “We use cookies”. |
| Text | Blank | The banner's text. Blank means the default text. |
| Privacy notice | None | A page the banner links to. |

Show only the categories your site uses. With neither checked there's nothing to ask, so the banner is off. Necessary cookies are always on, and visitors aren't asked about them.

When you change the categories shown, visitors who've already chosen are asked again.

### Permission

Wagtail registers one permission for this screen: change (`wagtail_cookie_consent.change_cookieconsentsettings`). Give it to a group under **Settings → Groups**. A user without it doesn't see **Settings → Cookie consent**. Administrators always have it.

### Django settings

| Setting | Default | What it does |
|---|---|---|
| `WAGTAIL_COOKIE_CONSENT_HIDE_FROM_BOTS` | `True` | The banner hides itself from automated browsers and crawlers. Set it to `False` to see the banner in browser tests: see [See the banner in browser tests](how-to.md#see-the-banner-in-browser-tests). |

## Template tags

```django
{% load wagtail_cookie_consent %}
```

Both tags need the request in the template context (`django.template.context_processors.request`).

### `{% cookie_consent %}`

The banner, with its scripts and stylesheet. Put it in `<head>`, once per page. It takes no arguments.

It renders nothing when the banner is off: “Show the banner to” is “No one”, no category is checked, or the page is a Wagtail preview.

### `{% cookie_settings_link %}`

A button that reopens the visitor's choices.

```django
{% cookie_settings_link %}
{% cookie_settings_link "Cookies" class="footer-link" %}
```

| Argument | Default | What it does |
|---|---|---|
| The label, as the first argument | “Cookie settings” | The button's text. |
| Any keyword argument | None | Becomes an HTML attribute on the button, such as `class`. |

It renders `<button type="button" data-cc="show-preferencesModal">`, and nothing when the banner is off.

## Script API

### The `wagtail-cookie-consent:change` event

Sent on `document` with the visitor's choice. Its `detail` has `true` or `false` for each category your site shows:

```js
document.addEventListener("wagtail-cookie-consent:change", (event) => {
  event.detail; // { analytics: true, marketing: false }
});
```

It's sent when the visitor chooses, when they change their choice, and on each page load once a choice is stored. Before a visitor has chosen, no event is sent. A stored choice is announced as soon as `{% cookie_consent %}` runs, and again once the banner has loaded.

### `window.wagtailCookieConsent`

There only when the banner is on.

| Member | What it is |
|---|---|
| `categories` | The categories your site shows, such as `["analytics", "marketing"]`. |
| `get()` | The visitor's choice, such as `{ analytics: true, marketing: false }`, or `null` before a choice. |
| `set(choice)` | Stores a choice, as the banner would, and announces it with the `wagtail-cookie-consent:change` event. A category left out is refused. Returns a promise. |
| `hideBanner()` | Closes the banner without a choice, on a page that asks in its own way. |

See [Build your own consent page](how-to.md#build-your-own-consent-page).

### The cookie

The choice is stored in a cookie named `cc_cookie`, for 182 days. Read the choice through the event or `get()`, not from the cookie.
