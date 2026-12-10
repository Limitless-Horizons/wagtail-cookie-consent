# How-to

## Add the Cookie settings link

`{% cookie_settings_link %}` renders a button that reopens the visitor's choices. Give it your own label and HTML attributes:

```django
{% cookie_settings_link "Cookies" class="footer-link" %}
```

It has to come from this tag, or carry the same `data-cc="show-preferencesModal"` attribute, so it can't be an ordinary link an editor adds in the CMS. When the banner is off, the tag renders nothing.

The tag's arguments are in the [template tags reference](reference.md#template-tags).

## Act on the visitor's choice

The package doesn't block or load other scripts for you, and it doesn't delete cookies another script has set. Your own code acts on the choice.

The banner announces the visitor's choice as a `wagtail-cookie-consent:change` event on `document`. Its `detail` has `true` or `false` for each category your site shows:

```js
document.addEventListener("wagtail-cookie-consent:change", (event) => {
  if (event.detail.analytics) {
    // The visitor allows analytics cookies.
  }
});
```

The event is sent when the visitor chooses, when they change their choice, and on each page load once a choice is stored. Before a visitor has chosen, no event is sent.

A stored choice is announced as soon as `{% cookie_consent %}` runs, and again once the banner has loaded. Add your listener before `{% cookie_consent %}` to hear it at the earliest, and make it safe to run more than once.

[wagtail-google-tag](https://github.com/Limitless-Horizons/wagtail-google-tag) listens for this event and updates Google's Consent Mode with it. Put `{% google_tag %}` before `{% cookie_consent %}`.

## Build your own consent page

A page of your own can show the visitor's choice and change it, for example a page where visitors manage everything they've agreed to. Here, a site's consent page shows the cookie choice as one checkbox among its own:

![A site's own consent management page, with checkboxes for its marketing email and visit tracking and for analytics cookies, and Allow everything, Withdraw everything and Save my choices buttons](images/consent-page.jpg)

The banner's script defines `window.wagtailCookieConsent` for that:

```js
const consent = window.wagtailCookieConsent;

consent.categories; // The categories your site shows: ["analytics", "marketing"]
consent.get(); // { analytics: true, marketing: false }, or null before a choice

// Store a choice, as the banner would. Returns a promise.
consent.set({ analytics: false, marketing: false });

// Close the banner without a choice, on a page that asks in its own way.
consent.hideBanner();
```

`set()` announces the choice with the same `wagtail-cookie-consent:change` event, so everything that acts on the banner's choice acts on this one too. A category you leave out of `set()` is refused.

`window.wagtailCookieConsent` is there only when the banner is on. On such a page, give refusing the same prominence as agreeing, as the banner does.

The members of `window.wagtailCookieConsent` are listed in the [script API reference](reference.md#script-api).

## Change the colors

The banner's colors come from vanilla-cookieconsent's CSS variables. Set them in your own stylesheet, loaded after `{% cookie_consent %}`:

```css
#cc-main {
  --cc-bg: #ffffff;
  --cc-primary-color: #1f2937;
  --cc-btn-primary-bg: #0f766e;
  --cc-btn-primary-hover-bg: #115e59;
}
```

Its [documentation](https://cookieconsent.orestbida.com/advanced/ui-customization.html) lists the variables.

## Add the banner to templates outside your base template

A template that doesn't extend your base template, such as a 404 page, needs the banner too:

```django
{% load wagtail_cookie_consent %}
...
{% cookie_consent %}
```

## See the banner in browser tests

The banner hides itself from automated browsers and crawlers. To see it in browser tests, set this in your test settings:

```python
WAGTAIL_COOKIE_CONSENT_HIDE_FROM_BOTS = False
```

## Troubleshoot

- **No banner on the page:** “Show the banner to” is “No one”, no category is checked, the page is a preview, or `collectstatic` hasn't run. Run `python manage.py check` too: it warns when the request isn't in the template context.
- **No banner, though it's on:** you've already chosen. Use the Cookie settings link, or delete the `cc_cookie` cookie.
- **No banner in browser tests:** see [Automated browsers](#see-the-banner-in-browser-tests).
