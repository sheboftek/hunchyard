HOME = f'''
<section class="hero"><div class="print big">{cover(0)}{ring(3)}</div><div class="say"><h1>Every post waits for your yes</h1><p class="lead">Hunchyard is commercial software for creator teams. Plan the week, look at each post, approve it, and it goes out on time.</p>
<p class="open"><a class="btn" href="{APP}">Open Hunchyard</a> <span>For invited teams</span></p>
<div class="next"><p class="when">Tonight at 9:30</p><p>Three coats, one winter</p><ol><li class="d">Approved</li><li class="d">Sent</li><li class="h">Waiting on Instagram</li><li>Live</li></ol></div></div></section>
{FILM}
<section class="wide"><h2>How a post goes out</h2><ol class="steps">
<li><h3>Add it</h3><p>Upload a video or up to ten photos. Write the caption, choose the account, pick a day and a time.</p></li>
<li><h3>Look at it</h3><p>You see the post as it will appear: the cover, the words, the account it goes to and whether it carries an AI label.</p></li>
<li><h3>Approve it</h3><p>Nothing is sent before a person approves that exact version. Change one word and it needs a new approval.</p></li>
<li><h3>Watch it land</h3><p>Hunchyard sends it at the time you chose, shows where it is, and tells you in plain words if the platform refused it.</p></li></ol></section>
<section class="wide two"><h2>What is inside</h2><dl>
<div><dt>One calendar for all your creators</dt><dd>Every account side by side, with the free places easy to see.</dd></div>
<div><dt>Results you can compare</dt><dd>Views, watch time, saves and shares, read at the same age for every reel. A new post is never judged against one that had a month longer.</dd></div>
<div><dt>Ideas from what already works</dt><dd>Public posts that did far better than usual for their creator, with a note on what may have caused it.</dd></div>
<div><dt>Help with the words</dt><dd>Suggestions for captions, hooks and replies, written by Claude, an AI model. They stay suggestions until you use them.</dd></div>
<div><dt>Pause or stop at any time</dt><dd>Pause one creator without touching the others, or stop everything with one button.</dd></div>
<div><dt>Honest labels</dt><dd>Posts made with AI carry the platform's AI label. It is on unless you decide otherwise for an account.</dd></div></dl></section>
<section class="wide two"><h2>Platforms</h2><dl>
<div><dt>Instagram</dt><dd>Reels, photos and carousels on professional accounts, through Instagram's official connection. You sign in on Instagram, and Hunchyard never sees your password.</dd></div>
<div><dt>TikTok</dt><dd>Working in TikTok's Sandbox, and open to customers once TikTok has approved it. You sign in on TikTok, see which account a video goes to, choose who can view it and whether comments, Duet and Stitch are on, and press Post yourself. You can also send a video to your TikTok inbox and finish it there.</dd></div></dl></section>
<section class="wide two"><h2>Who it is for</h2><div class="prose"><p>Hunchyard is made for commercial use, not for private or personal use. It is for studios, agencies and teams that run creator accounts as a business. Access is by invitation, so that each team is set up properly. The first accounts on it are creators our own team runs.</p><p><a class="btn" href="contact.html">Ask for access</a></p></div></section>'''
page("index.html", "Hunchyard: plan, approve and schedule creator posts", "Commercial software for creator teams. Plan the week, approve each post, and it goes out on time.", HOME, "home")

PRIV = f'''<article class="prose doc"><h1>Privacy Policy</h1><p class="date">Last updated {DATE}</p>
<p>This policy covers the Hunchyard web application and this website. "We" means the team that runs Hunchyard. "You" means a person who uses Hunchyard or connects an account to it.</p>
<h2>In short</h2><ul><li>We use your data to plan, publish and measure your own posts.</li><li>We do not sell it, and we show no advertising.</li><li>Nothing is published until a person approves it.</li><li>You can disconnect an account or ask us to delete your data at any time.</li></ul>
<h2>What we collect</h2>
<h3>Your sign-in</h3><p>You sign in with a Google account. We receive your email address to check that you have access.</p>
<h3>Connected Instagram accounts</h3><p>When you connect an account, Instagram gives us its ID, username, profile picture, number of followers and an access key. With that key we can publish posts you approved, read the results of the account's posts, read comments on them and send the replies you set up. We never receive your Instagram password.</p>
<h3>Connected TikTok accounts</h3><p>The TikTok connection works in TikTok's Sandbox with test accounts, and opens to customers once TikTok has approved it. When you connect an account, TikTok gives us its ID, display name, username, profile picture, posting options and an access key. We use them to show which account a video goes to and to send a video to TikTok when you press Post, or to your TikTok inbox if you prefer to finish it there. We keep a list of what was sent and its status. We do not use TikTok data for advertising and do not sell it or pass it to anyone except the service providers named below.</p>
<h3>What you add</h3><p>Videos, photos, covers, captions, posting times, notes and the settings of each creator.</p>
<h3>Results and comments</h3><p>Views, watch time, likes, saves, shares and similar numbers of your posts, audience totals such as country and age group when the platform shares them, and comments on your posts with the commenter's username and text.</p>
<h3>Public posts</h3><p>For ideas, we look at public posts of other accounts: the link, the caption, public numbers, the username and pictures from the post.</p>
<h3>This website</h3><p>These pages set no cookies and use no analytics. They are hosted by GitHub, which may log technical data such as IP addresses. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</p>
<h2>What we use it for</h2><ul><li>To publish approved posts at the time you chose.</li><li>To show and compare results.</li><li>To suggest ideas, captions and replies.</li><li>To keep the service secure and find faults.</li></ul>
<h2>Who else handles it</h2><ul><li><strong>Google Cloud</strong> hosts the application, the database and the files, in the United States.</li><li><strong>Anthropic</strong> provides Claude, the AI model behind suggestions. For a suggestion we send what it needs, such as a caption, pictures from a video, results, or the text and username of a comment. Access keys are never sent.</li><li><strong>Meta (Instagram)</strong>, and TikTok when it is available, receive the posts and replies you publish there.</li></ul><p>We may also share data when the law requires it.</p>
<h2>How long we keep it</h2><p>We keep your data while you use Hunchyard. Deleting a post in Hunchyard deletes its files. Disconnecting an account deletes its access key, its account record and its current results. Older notes about past posts and comments stay until you ask us to delete them. Copies in backups can remain for a limited time after that.</p>
<h2>Deleting your data</h2><p>Disconnect an account in Hunchyard, or remove Hunchyard in the settings of Instagram or TikTok. To have everything deleted, write to us through {say}. We answer within 30 days.</p>
<h2>Your rights</h2><p>Depending on where you live, you may have the right to see, correct, delete or receive a copy of your data, to object to how we use it, and to complain to a data protection authority. This also applies if you only commented on a post. Write to us through {say}.</p>
<h2>Security</h2><p>Connections are encrypted. Access keys are kept in a separate secret store. Only people with access to a workspace can open it. No system is perfectly secure, and we will tell you if something happens that affects your data, as the law requires.</p>
<h2>Age</h2><p>Hunchyard is for people aged 18 and over. We do not knowingly collect data from children who use it.</p>
<h2>Changes</h2><p>When this policy changes, we update the date at the top. If a change matters to how your data is used, we tell you before it applies.</p>
<h2>Contact</h2><p>Questions about this policy: {say}.</p></article>'''
page("privacy.html", "Privacy Policy | Hunchyard", "What data Hunchyard collects, what it is used for, who handles it and how to have it deleted.", PRIV)

TERMS = f'''<article class="prose doc"><h1>Terms of Service</h1><p class="date">Last updated {DATE}</p>
<p>These terms apply when you use Hunchyard. By using it you accept them. If you use it for a company, you confirm that you may accept them for that company.</p>
<h2>What Hunchyard does</h2><p>Hunchyard is commercial software for creator teams. It is offered to businesses for commercial use, not for private or personal use. It helps you plan, approve, schedule and measure posts on social accounts that you own or are allowed to manage.</p>
<h2>Access</h2><p>Access is by invitation. You must be 18 or older. Keep your sign-in safe, and tell us if someone else may have used it. If a paid plan applies to you, we agree the price with you in writing before you pay anything.</p>
<h2>Your accounts and approvals</h2><ul><li>Connect only accounts that you own or have permission to manage.</li><li>You decide what is published. A post goes out only after a person approves it, and you are responsible for what you approve.</li><li>You can disconnect an account at any time.</li></ul>
<h2>Your content</h2><p>Your videos, photos and words stay yours. You allow us to store, convert and send them, only as far as needed to run Hunchyard for you. You confirm that you have the rights to everything you publish, including music and the likeness of people shown.</p>
<h2>Rules</h2><p>Do not use Hunchyard to:</p><ul><li>publish anything unlawful, deceptive, hateful or harmful, or impersonate a real person;</li><li>hide that realistic content was made with AI where a platform or the law asks you to say so;</li><li>send spam, or buy or fake views, followers or comments;</li><li>break into, overload or copy the service.</li></ul>
<h2>Platforms</h2><p>When you publish, the platform's own rules apply too: <a href="https://help.instagram.com/581066165581870">Instagram's Terms of Use</a>, and <a href="https://www.tiktok.com/legal/page/row/terms-of-service/en">TikTok's Terms of Service</a> once that connection is available. Platforms can refuse, limit or remove posts and can change or end their connection. We do not control that.</p>
<h2>AI suggestions</h2><p>Suggestions are written by an AI model and can be wrong. Check them before you use them.</p>
<h2>Availability</h2><p>We work to keep Hunchyard running and posts on time, but we cannot promise that it never fails. It is provided as it is, as far as the law allows. We do not promise views, followers or income.</p>
<h2>Liability</h2><p>As far as the law allows, we are not liable for indirect losses such as lost profit, lost reach or lost data. Nothing in these terms limits liability that the law does not allow us to limit.</p>
<h2>Ending</h2><p>You can stop using Hunchyard at any time and ask us to delete your data. We may suspend or end access if these terms are broken or if a platform or the law requires it. Where we can, we tell you first.</p>
<h2>Law</h2><p>These terms follow the applicable law, without regard to conflict of law rules. Rights that you have as a consumer where you live stay in place.</p>
<h2>Changes</h2><p>When these terms change, we update the date at the top and tell you about changes that matter before they apply.</p>
<h2>Contact</h2><p>Questions about these terms: {say}. How we handle data is described in the <a href="privacy.html">Privacy Policy</a>.</p></article>'''
page("terms.html", "Terms of Service | Hunchyard", "The terms for using Hunchyard, commercial software for creator teams.", TERMS)

WRITE = f'<p><a class="btn" href="mailto:{MAIL}">Write to {MAIL}</a></p>' if MAIL else f'<p><a class="btn" href="{ISSUES}">Write to us on GitHub</a></p><p>Messages there are public, and you need a GitHub account. Please leave out anything private. Say what it is about, and we will arrange a private way to continue.</p>'
page("contact.html", "Contact | Hunchyard", "Ask for access to Hunchyard, ask about your data, or report a problem.", f'''<article class="prose doc"><h1>Contact</h1><p>Ask for access, ask about your data, or tell us about a problem.</p>{WRITE}
<h2>Asking for access</h2><p>Tell us what kind of team you are, how many creator accounts you run and on which platforms.</p><h2>Deleting data</h2><p>Name the account it is about. We may ask you to show that it is yours before we delete anything. Details are in the <a href="privacy.html">Privacy Policy</a>.</p></article>''')
page("404.html", "Page not found | Hunchyard", "This page does not exist.", '<article class="prose doc"><h1>This page does not exist</h1><p><a class="btn" href="/">Go to the first page</a></p></article>')

# Where TikTok sends people back after they sign in. It hands the answer to the application that asked. Only fixed addresses, never one taken from the link.
BACK = {"mac": "http://127.0.0.1:8341/connect/tiktok/callback"}
import json
pathlib.Path("connect/tiktok.html").write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="referrer" content="no-referrer"><title>Connecting TikTok | Hunchyard</title><link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../site.css"></head><body><header><a class="wm" href="../index.html" aria-label="Hunchyard">{WM}</a></header><main id="main"><article class="prose doc"><h1>Connecting TikTok</h1><p id="t">Taking you back to Hunchyard.</p></article></main><script>
const back = {json.dumps(BACK)}, q = new URLSearchParams(location.search), to = back[(q.get('state') || '').split('.')[0]], keep = new URLSearchParams()
for (const k of ['code', 'scopes', 'state', 'error', 'error_description']) if (q.has(k)) keep.set(k, q.get(k))
if (to && q.has('state')) location.replace(to + '?' + keep); else document.getElementById('t').textContent = 'This page finishes a TikTok connection. Start it in Hunchyard.'
</script></body></html>''')
