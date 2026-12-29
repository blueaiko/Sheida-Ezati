# VibeMatch | Chat and alternatives

[Competitive analysis](01-competitors.md) · [Messaging paths](#messaging-paths) · [Alternatives](#alternatives) · [Pilot design](#pilot-design)

## Recommendation

Start with a **two-way recommendation exchange**. Test whether optional free-text chat adds enough repeat interaction to justify the moderation work. Do not assume that more messages mean better friendships.

### Example: a film exchange

1. **Explain the match.** “You both saved *Arrival*. Want to swap quiet science-fiction films?” Either person can pass privately.
2. **Exchange picks.** Each person chooses one title. Reveal both once each has contributed. If the other person does not respond, keep the first pick in its owner's library.
3. **Invite a response.** Offer “Already seen it”, “Saved for later” and “Send another”. Only an explicit reply notifies the partner.
4. **Offer a choice.** Continue swapping, leave the exchange, or request chat in the chat-enabled variant. Open the thread only after both opt in.

### Classification

A messaging path allows free-form conversation between users or within a group. It need not be synchronous. The alternative paths below can work without an open chat thread. These are **interaction patterns, not mutually exclusive app categories**. A privacy notice is weaker evidence than a feature guide; unverified capabilities are marked explicitly.

## Messaging paths

| Product | Interaction | Design implication for VibeMatch |
| --- | --- | --- |
| [Boo](https://boo.world/faq) | Profile-based chat | Keep the shared interest visible above the thread so the opener feels personal. |
| [Bumble For Friends](https://support.bumblebff.com/) | Friend conversations | Ask both people to choose a topic privately, then reveal the overlap. |
| [Turn Up](https://play.google.com/store/apps/details?id=com.dately&hl=en_US) | Music-based introductions | Attach a playable or linked pick to the opener; provide a text fallback. |
| [We3](https://www.we3app.com/tribes/) | Trio chat | Give each member a turn to suggest a film; allow a pass without explanation. |
| [Noobly](https://play.google.com/store/apps/details?id=com.theedo.noobly&hl=en_US) | Player coordination | Offer an optional viewing window without exposing a detailed schedule. |
| [Meetup](https://help.meetup.com/hc/en-us/articles/48377254200589-Joining-event-chats-and-third-party-messaging-on-Meetup) | Event chat | Limit discussion to participants and state when the room closes. |
| [Discord](https://support.discord.com/hc/en-us/articles/7924992471191-Message-Requests) | Channels and message requests | Keep unsolicited requests outside the main inbox and make declining silent. |
| [Pinterest](https://help.pinterest.com/en/article/send-messages) | Pin sharing and messages | Send a specific item with a choice: save, suggest another, or pass. |
| [Spotify](https://newsroom.spotify.com/2025-08-26/introducing-messages-an-easier-way-to-share-what-you-love-on-spotify/) | Messages and content sharing | Separate reactions from invitations to chat. Check account and market eligibility. |
| [Strava](https://support.strava.com/hc/en-us/articles/19255175017997-Messaging-on-Strava) | Activity sharing and messaging | Let users restrict who can contact them independently of profile visibility. |
| [Goodreads](https://help.goodreads.com/s/article/How-do-I-send-a-direct-message-to-another-Goodreads-member) | Direct messages | Treat a shared shelf as context, not permission to contact someone. |
| [Musicboard](https://musicboard.app/privacy) | Private messaging referenced in privacy materials | Use a review as optional context. Verify current inbox access before treating this as a chat benchmark. |

## Alternatives

| Product | Interaction | Design implication for VibeMatch |
| --- | --- | --- |
| [Letterboxd](https://letterboxd.com/about/) | Review comments | Thread discussion under a film and mark spoilers. A public comment is not consent to a DM. |
| [Goodreads](https://help.goodreads.com/s/article/How-do-I-send-a-direct-message-to-another-Goodreads-member) | Shelf and group discussion | Offer chapter checkpoints for spoiler-safe replies. Goodreads also supports direct messages. |
| [Duolingo](https://blog.duolingo.com/friends-quests/) | Friends Quests | Show progress toward a joint goal without ranking partners. A nudge is not free text. |
| [Slowly](https://help.slowly.app/hc/en-us/articles/115001835772-When-will-my-penpal-receive-my-letter) | Delayed letters | Show an expected response window rather than an online indicator. Letters are private free text, not live chat. |
| [Last.fm](https://www.last.fm/) | Listening comparisons | Ask which shared artist still matters. Current private messaging was not verified. |
| [TasteDive](https://tastedive.com/) | Recommendation browsing | Offer a book-to-film swap. Messaging availability is unverified; discovery works independently. |

## Pilot design

**Question:** After a completed swap, does offering optional chat increase repeat interaction compared with structured exchanges alone?

| Variant | Experience after the first swap | Main risk |
| --- | --- | --- |
| A — Structured only | More swaps, shared list and preset replies | Partners may want to explain their choices. |
| B — Optional chat | Everything in A plus mutual opt-in to free text | Unwanted contact or pressure to reply. |

Randomize pairs immediately after their first completed swap. Enroll each participant in only one pilot pair. Keep matching, prompts and notifications identical. Analyze everyone as assigned, including pairs who never enable chat.

### Measurement

- **Primary outcome:** Share of randomized pairs where both members contribute on at least two distinct UTC dates in the seven days after assignment. Exclude the initial swap. Count sent recommendations, explicit replies and chat messages, not views, private saves or automated notifications.
- **Before assignment:** Track completed first swaps divided by accepted introductions. A low rate points to a problem that this chat experiment cannot resolve.
- **Diagnostics:** Compare time to the next reciprocal exchange, mutual chat opt-in and the share of pairs with only one active member. Ask both partners privately whether they would interact again.
- **Safety:** Track blocks, reports and unwanted-contact survey responses per assigned pair. Review severe incidents immediately. Provide mute, block, report and exit in both variants. Blocking must stop further contact and rematching.
- **Privacy:** Log pseudonymous pair ID, variant, actor, event type and time. Keep message bodies out of analytics.

### Decision rule

Before enrollment, set the smallest worthwhile improvement, safety limits and required sample size using baseline data. Wait for complete observation windows. Compare the absolute difference in repeat interaction rates with a confidence interval. Expand chat only if the improvement is meaningful and safety remains acceptable. If results are inconclusive, keep the simpler flow and interview pairs who stopped after one swap.
