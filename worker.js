// X shows usethisname.com as a plain link, without a picture (his ask, 28 December 2026).
// Only X's own reader gets the pages without the share tags. WhatsApp, iMessage, Telegram, Google and people get the normal page.
// iMessage and Telegram also write "Twitterbot" in their name, but never at the start: X does.
const isX = (request) => /^Twitterbot\b/i.test(request.headers.get("user-agent") || "");
const remove = { element: (tag) => tag.remove() };

export default {
  async fetch(request, env) {
    const page = await env.ASSETS.fetch(request);
    if (!isX(request) || !(page.headers.get("content-type") || "").startsWith("text/html")) return page;
    return new HTMLRewriter().on('meta[property^="og:"]', remove).on('meta[name^="twitter:"]', remove).transform(page);
  },
};
