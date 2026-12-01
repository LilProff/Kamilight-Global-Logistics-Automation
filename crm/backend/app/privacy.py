"""Public privacy notice. Meta needs this link to publish the WhatsApp app; customers can open it too. No login."""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(include_in_schema=False)

UPDATED = "1 December 2026"
WHATSAPP = "+234 707 660 9307"

PAGE = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacy notice | Kamilight Global Logistics</title>
<link rel="icon" href="/icon-64.png">
<style>
  :root {{ --ink:#1d2430; --muted:#5b6575; --line:#e3e7ee; --bg:#f7f8fa; --card:#fff; --accent:#0b5cad; }}
  @media (prefers-color-scheme: dark) {{ :root {{ --ink:#e8ebf0; --muted:#a3acba; --line:#2b3340; --bg:#11151b; --card:#181d25; --accent:#6aa8ff; }} }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }}
  main {{ max-width:720px; margin:0 auto; padding:32px 16px 64px; }}
  article {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:28px 24px; }}
  h1 {{ font-size:1.6rem; line-height:1.25; margin:0 0 4px; }}
  h2 {{ font-size:1.1rem; margin:28px 0 6px; }}
  p, li {{ color:var(--ink); }} ul {{ padding-left:1.2rem; }}
  .muted {{ color:var(--muted); font-size:.92rem; }}
  a {{ color:var(--accent); }}
</style></head>
<body><main><article>
<h1>Privacy notice</h1>
<p class="muted">Kamilight Global Logistics (KGL), Lagos, Nigeria. Last updated {UPDATED}.</p>

<p>This notice explains what information we keep about you when you deal with us or message us on WhatsApp,
why we keep it, and how you can see, change or delete it.</p>

<h2>What we keep</h2>
<ul>
  <li>Your name, phone number, email address, company and city.</li>
  <li>Details of your shipments and enquiries: routes, goods, quotes and dates.</li>
  <li>Messages you send us on WhatsApp, and our replies.</li>
  <li>Whether you have agreed to receive updates and offers from us.</li>
</ul>

<h2>Why we keep it</h2>
<ul>
  <li>To answer your questions and give you quotes.</li>
  <li>To arrange your shipments and keep you updated on them.</li>
  <li>To send you offers and news, only if you have agreed to receive them.</li>
</ul>

<h2>Offers and updates: how to stop them</h2>
<p>We only send offers to people who have agreed to receive them. Reply <strong>STOP</strong> to any of our
WhatsApp messages at any time and we will stop sending you offers for good. You will still get replies to
questions you send us.</p>

<h2>Replies from our AI assistant</h2>
<p>Some replies on our WhatsApp line are written by an AI assistant. It only uses information KGL has given it
about our services, and it passes your chat to a member of staff when a person is needed. You can ask to speak
to a person at any time. Voice notes and pictures always go to our staff.</p>

<h2>Who else sees it</h2>
<p>We do not sell your information. We use a few service providers to run our systems, and they only use
your information to do that work for us:</p>
<ul>
  <li>Meta (WhatsApp), to send and receive messages.</li>
  <li>Anthropic, to produce the AI assistant's replies.</li>
  <li>Render and Supabase, to host our customer system securely.</li>
</ul>
<p>We may also share details with carriers, customs agents and authorities when that is needed to move your goods
or required by law.</p>

<h2>How long we keep it</h2>
<p>We keep your information while you are our customer or are in touch with us, and for as long as we need it
to meet our legal, tax and accounting duties. After that we delete it.</p>

<h2>How we protect it</h2>
<p>Only KGL staff with their own password-protected accounts can see customer records, and information is sent
over encrypted connections.</p>

<h2>Your rights, and how to delete your data</h2>
<p>Under the Nigeria Data Protection Act 2023 you can ask to see the information we hold about you, have it
corrected, or have it deleted. You can also object to offers at any time.</p>
<p>To ask, send us a WhatsApp message at <strong>{WHATSAPP}</strong> saying, for example,
"Please delete my data". We will confirm when it is done, within 30 days. This also covers any information
received through our WhatsApp line on Facebook's or Meta's systems.</p>

<h2>Changes to this notice</h2>
<p>If we change this notice we will update the date at the top of this page.</p>

<p class="muted">Questions? Message us on WhatsApp at {WHATSAPP}.</p>
</article></main></body></html>"""


@router.get("/privacy", response_class=HTMLResponse)
@router.get("/privacy/", response_class=HTMLResponse)
def privacy() -> HTMLResponse:
    return HTMLResponse(PAGE)
