# Combined site: notes

One repo, one folder per tool, so all tools share browser storage. Sources are in `_source/<tool>/`; run `python3 tools/build.py` after any change. Not yet switched over: the old repos still serve the live site.

## Owner's rules
- Keep his name off the pages. No "not official" disclaimer on pages (the Bill Packet PDF agenda notice stays). Keep "Nebraska Legislature" off the Bill Packet page and notice.
- No outside widgets on any page: every page on this domain can read all saved data. The same applies to tags added in Google Tag Manager (GTM-58H94WWH, on every live page).
- The home opening line stays. Short wording, title-case headings and buttons, one "Are You Sure?" pop-up style, paw print favicon on every page.
- Preview before publishing; publish only when he says.
- Never name the drafting software vendor in code or repos, including commit messages.
- The tracker is in beta: do not link it from the home page until he says.

## Saved data
The home page's Download All and Restore cover the keys listed in `index.html`. Add any new key to that list.

## Still to do at switch time
1. Back up Whip Sheet and tracker data on the old addresses.
2. Make this repo public (or move to a paid plan).
3. Verify cameronstoolkit.com for the organization; move the custom domain (add `CNAME` here) and update DNS.
4. Paste `_source/packet/relay/worker.js` into the Cloudflare Worker (allows the new and old addresses). Remove the old addresses later.
5. Forward the old subdomains with Cloudflare redirect rules.
