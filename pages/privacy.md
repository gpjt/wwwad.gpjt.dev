# Privacy on the gpjt.dev World-wide WAD sites

*Last changed on 30 December 2026.*

This page covers the seven World-wide WAD sites that I, Giles Thomas,
run:

- the Interstice, `interstice.gpjt.dev`
- Amagasa-Dōri, `amagasa.gpjt.dev`
- Palazzo Lariano, `palazzo.gpjt.dev`
- Hainmoor, `hainmoor.gpjt.dev`
- Nerathis, `nerathis.gpjt.dev`
- Tallowwick, `tallowwick.gpjt.dev`
- Vaporum Base, `vaporum.gpjt.dev`

**It covers no other site.** Anyone can build a World-wide WAD site.
A portal in one of mine may lead to one, and there may be others that
nothing of mine links to. Each is run by whoever built it, and what
happens to your data there is up to them, however much the site looks
like one of these. The address bar says whose site you are on: mine
all end in `.gpjt.dev`.

I do not want your personal data. It is a nuisance to look after and
a temptation to hackers. So the sites keep as little as they can, and
this page lists all of it.

## The short version

- **If you only look around**, my server keeps nothing about you but
  its ordinary web log, for seven days.
- **If you sign in with Google**, my server keeps three things from
  what Google sends: your email address, your first name and the
  number by which Google knows the account. The address is written
  to the server's log, which is kept for seven days. I use it for one
  thing: blocking the account of someone who misbehaves.
- **What you type or say** is passed on to the people it is for and
  is not kept. The one exception is the bots, below.
- There are no adverts, no analytics and no tracking. Nothing is
  sold, and nothing is passed on except as this page describes.

## If you only look around

Until you have signed in and joined in, you are a *watcher*. Nobody
else is shown that you are there. People who have joined in are told
only how many watchers there are.

Like any web server, mine notes each request in a log: your IP
address, the time, the address you asked for, the page you came from
and how your browser describes itself. While you sign in or turn on
voice, the address asked for includes a code that works once. That
log is kept for seven days.

Each site's page also fetches files from one or two other companies,
which therefore see your IP address and which site sent you:

- the 3D library, three.js, from jsDelivr (every site);
- fonts, from Google Fonts (Amagasa-Dōri, Palazzo Lariano, Hainmoor
  and the Interstice).

Nothing else is fetched from anywhere but the site itself. A site may
have ordinary links to other websites, as Tallowwick's credits for
its music do. Following one takes you there, as any link does, and
that website learns what any website does of a visitor.

## If you sign in with Google

Google sends my server a description of your account. Going by
Google's documentation, it can hold your full name, your email
address and the address of your profile picture. It never includes
your password or your contacts. My server keeps three things from it
and discards the rest:
the email address, your first name if there is one, and the number by
which Google knows the account.

- **The first name** is only a suggestion for what to call you. You
  choose the name other people see, and it need not be yours.
- **The email address** is there for blocking. Each time you connect,
  the server checks that the account is not blocked. And if someone
  misbehaves, the log tells me which account was behind the name
  they were using, so that I can block it.
- **A cookie** in your browser holds the three things, with the
  site's name and the date the cookie runs out. It is how the site
  knows you next time. It is signed so that it cannot be altered,
  but it is not encrypted: anyone who can open your browser's
  cookies can read the address in it, though a page's scripts
  cannot. It lasts thirty days, each site has its own, and signing
  out removes it.

**Once you have pressed "Join in" on a site, your browser
remembers.** Each later visit there joins you in as the page opens,
with nothing pressed, until you sign out or the cookie runs out.
Arriving through a portal with a name joins you in too, on a site
where you are signed in, though that by itself is not remembered.

The server's own log, kept for seven days, notes these things, each
with the time:

- that you signed in, with the email address;
- a sign-in that failed or was refused, with the reason and, where
  there is one, the email address;
- each time you joined in, with the name you chose, the email
  address and a number given to that visit;
- that you left, with the name and that number;
- that a voice connection closed, with that number and counts of
  the pieces of sound passed on and dropped, which show roughly for
  how long sound was sent. Nothing of the sound itself.

So for seven days the log shows when each account came and went. It
notes nothing you type or say, and nowhere you go. Taken with the web
server's log, which notes the moment of each sign-in too, it can tie
an email address to an IP address.

There is no database of accounts. Apart from the log and the list
below, the server keeps nothing about you once you leave.

**If your account is blocked**, its email address goes in a list on
the server, and stays there until I take it off. A blocked account
can still look around, as anyone can, but cannot join in. Blocking
takes effect the next time the account connects. To put someone out
at once I restart the site as well.

## What other people see

When you have joined in, everyone on that site is sent where you are
and which way you are looking, as you move. People who have joined in
see the name and colour you chose. Watchers see you too, but with a
number for a name ("Denizen 12") and a colour picked at random.

The server keeps none of this, but for the name you chose, which is
in its log as described above.

## Text chat and voice

- **Text chat** goes to everyone who has joined in on that site,
  wherever they are standing. Watchers are shown that you said
  something, and when, as "…", and not the words. The server passes
  it on and keeps no copy. Each page that was sent a line holds it,
  with up to forty of the latest, until that page is closed.
- **Voice** is sent only while your microphone is on, and the
  microphone is never turned on without your pressing its button
  during that visit. It goes to people who have joined in and are
  near you in the scene. Watchers get none, and neither do bots. It
  goes through my server and never straight from one browser to
  another, so no other visitor learns your IP address. The server
  passes it on and keeps none of the sound. Its log notes only that
  a voice connection closed, as described above.

**Nothing in a scene makes a voice private.** Your voice may be sent
to anyone near you, whatever stands between you. In some sites a
wall, a closed door or the like makes a voice fainter for the
listener, or silent, but their browser has still been sent it. A
listener is sent only a few voices at once, so in a crowd not
everyone near you is sent yours; that is not something to rely on
either.

So treat chat and voice as you would talking in a public place, and
remember that nothing stops someone else from copying what they read
or recording what they hear.

## Portals

A portal is a link to another site. When you walk through one, the
link carries the name of the site you came from and where you should
arrive. If you had joined in, it also carries the name and colour you
chose, so that you need not choose them again.

These travel in the part of the address after the `#`, which a
browser does not send to the server when it asks for the page. The
page you arrive at reads them, takes all but the place to arrive out
of the address bar, keeps the name and colour in your browser as its
own, and offers them to its server, whether or not you are signed in
there.

If the portal leads to a site that someone else runs, that site is
given them.

## Bots

Some sites have characters run by programs. Each is marked **BOT**
beside its name. A bot is sent what anyone who has joined in is sent:
everyone's name and colour, where they are and which way they are
looking, and all the text chat on its site. It is sent no voice.
There are three, and any other will be listed here before it runs.
What each does with what it is sent:

- **Flavio**, the gardener at Palazzo Lariano, answers anything said
  within 3 metres of him, or within 12 metres if it has his name in
  it. He picks his answers from a list. Nothing he is sent goes
  anywhere or is kept.
- **Ivo**, at the noodle counter on Amagasa-Dōri, ignores anything
  said more than 2.5 metres from him. What is said nearer, by anyone,
  is sent to Anthropic, whose model writes his answers, along with
  the name you chose and up to twelve earlier lines from the last ten
  minutes.
- **Bert Shortmeasure**, the landlord in Tallowwick, attends only to
  people inside his pub. What you type within 3 metres of him, even
  to somebody else, or within 12 metres if it has his name in it, may
  be sent to OpenAI, whose model writes his answers; some things he
  answers by himself. Up to six of your earlier exchanges with him
  may go with it. He does not send the name you chose, or where you
  are, unless you type them yourself. He forgets the conversation
  when you leave the pub or the site, or after ten minutes without a
  word.

Ivo and Bert hold those recent lines in memory, not on disk. Their own
logs record no names and nothing anyone said. Anthropic and OpenAI
each say that by default they do not train their models on what is
sent this way, and that they keep it only for a limited time. Their
own pages say how long:
[Anthropic](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention),
[OpenAI](https://developers.openai.com/api/docs/guides/your-data).

## Avatars of your own

Palazzo Lariano lets you be drawn as a figure from a file of your
own. The file is sent to my server, which checks it and holds it in
memory, not on disk, while it is in use. A restart forgets it.
Everyone who has joined in there is sent the figure so that they can
draw you. Treat it as public.

## What your browser keeps

Each site keeps a few things in your own browser, so that you need
not set them again:

- the name and colour you chose, and that you have joined in before;
- your sound settings;
- whether your microphone was on last time, so that the site can
  remind you that it is now off. It never turns it on for you;
- whether the read-out of where you are is showing;
- at Palazzo Lariano, the avatar you chose.

While you sign in or sign out, the browser also notes where you were
standing, which way you were facing and the time, so that you come
back to the same spot. That is removed when you return, and is not
used if it is more than fifteen minutes old.

The only cookies are the sign-in cookie described above and one that
lasts ten minutes while you are signing in at Google, which holds a
random value and the place in the scene you should come back to.

Signing out removes the sign-in cookie and the note that you have
joined in before. It leaves your name, colour and settings. Clearing
the site's data in your browser removes all of it.

Two buttons copy something to your clipboard, and only when you press
them: one copies where you are standing and facing, the other your
sound settings.

## Where the sites run

All seven run on one machine that I rent from Hetzner, a hosting
company, in Germany. What your browser sends is encrypted until it
reaches my own software on that machine. The logs described on this
page are kept there and nowhere else: there are no backups of them.

## What I do with it

I use what is listed here to run the sites and to block people who
misbehave, and for nothing else. I will not sell it or use it to
contact you. It goes to nobody but those this page names: other
visitors, a site that a portal takes you to, the companies behind two
of the bots, and the two companies that the pages fetch files from.
The one exception would be the law making me hand something over.

## Asking about your data

Write to me at [giles@giles.net](mailto:giles@giles.net). You can
ask what I hold about you, or ask me to remove it. Since the logs
last seven days, there is rarely much to find.

## Changes to this page

When this page changes, the date at the top changes with it. Every
earlier version is in
[its history on GitHub](https://github.com/gpjt/wwwad.gpjt.dev/commits/main/pages/privacy.md).
