---
title: Contact the builders
kicker: PLAYER TWO?
description: Want to help solder, bring RetroMan to an event, or just say hi?
permalink: /contact/
---

The fastest way to reach the crew is a message on social media:

<div class="contact-links">
  <a class="btn" href="https://instagram.com/{{ site.socials.instagram }}">Instagram</a>
  <a class="btn btn--alt" href="https://www.facebook.com/{{ site.socials.facebook }}">Facebook</a>
</div>

{% if site.contact.email != "" %}
Or email us at [{{ site.contact.email }}](mailto:{{ site.contact.email }}).
{% endif %}

{% if site.contact.form_action != "" %}
<form class="form" action="{{ site.contact.form_action }}" method="POST">
  <label for="f-name">Name</label>
  <input id="f-name" name="name" required>
  <label for="f-email">Email</label>
  <input id="f-email" name="email" type="email" required>
  <label for="f-msg">Message</label>
  <textarea id="f-msg" name="message" rows="6" required></textarea>
  <button class="btn" type="submit">Send &#9656;</button>
</form>
{% endif %}
