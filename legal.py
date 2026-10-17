# Legal pages content for build.py (plain HTML fragments). Not legal advice.
EMAIL='kamdevsuraj03@gmail.com'
UPD='16 Oct 2026'
NOTE=f'<p class="sub">Last updated {UPD}. This page is a plain-language summary provided for transparency and is not legal advice.</p>'
def S(h,*ps): return f'<h2>{h}</h2>'+''.join(f'<p>{p}</p>' for p in ps)
CONTACT=S('Contact',f'Questions about this page: <a href="mailto:{EMAIL}">{EMAIL}</a>.')
PAGES={
'privacy':('Privacy Policy','How VibeStack Rankings handles data: newsletter emails via Resend, Vercel analytics, first-party click tracking, product orders, cookies, affiliate links and your choices.',
 S('Who we are','VibeStack Rankings ("we", "us") is an independent directory of AI tools for builders, run by Suraj Kumar.')+
 S('What we collect','<b>Newsletter:</b> if you subscribe, we store your email address with our email provider, Resend, to send the newsletter. Every email includes an unsubscribe link and you can unsubscribe at any time.',
   '<b>Analytics:</b> we use Vercel Web Analytics and Vercel Speed Insights to understand aggregate traffic and page performance. These are designed to work without third-party advertising cookies.',
   '<b>Click tracking:</b> we count clicks on outbound tool links (including /go/ links), promo impressions/clicks and promo-code copy events using our own first-party endpoint. These counts are aggregated and used to improve the site and report to partners in aggregate.',
   '<b>Accounts:</b> if you create an account we store your name, email address, a salted scrypt hash of your password (never the password itself), your saved tools and sign-up date in a private Vercel Blob store. Login uses one HttpOnly session cookie (vs_session) that expires after 30 days or when you log out. You can delete your account and this data from the Account page at any time.<br>'
  '<b>Product orders:</b> when you buy one of our products we store the product, order ID, payment method (UPI or PayPal), amount, your name, email address, the transaction ID you enter and the order status in a private Vercel Blob store, to verify your payment and email your download link. Payments themselves happen in your UPI app or on PayPal; we never see your bank or card details. Earlier waitlist sign-ups are no longer collected.<br>'
  '<b>Submissions and email:</b> if you submit a tool or email us, we keep what you send so we can respond.')+
 S('Cookies and local storage','We do not use advertising cookies. The site may use browser storage (for example session storage) to avoid counting the same promo impression twice in one session. You can clear or block this in your browser.')+
 S('Affiliate and third-party links','Some outbound links are affiliate links. When you click through, the destination site and any affiliate network may set their own cookies and process data under their own privacy policies, which we do not control.')+
 S('Sharing','We do not sell your personal data. We share data only with the service providers needed to run the site (such as Vercel for hosting and analytics and Resend for email), or where required by law.')+
 S('Your choices','You can unsubscribe from the newsletter at any time, and you can email us to ask for access to or deletion of data we hold about you.')+
 S('Children','The site is not directed at children under 13 and we do not knowingly collect their data.')+
 S('Changes','We may update this policy; the date above shows the latest version.')+CONTACT),
'terms':('Terms of Use','Terms for using VibeStack Rankings: editorial rankings, affiliate links, sponsored and featured listings, promo codes, third-party sites and no warranty.',
 S('Acceptance','By using VibeStack Rankings you agree to these terms. If you do not agree, please do not use the site.')+
 S('Editorial content','Rankings, verdicts and guides are our opinions, based on our own research. Tool features and prices change often; always check the official site before you buy.')+
 S('Affiliate links','Some links, including links under /go/, are tracked and may be affiliate links. We may earn a commission if you buy through them, at no extra cost to you. Commissions never decide rankings.')+
 S('Promo codes and deals','Deals and promo codes are provided by third parties or found publicly. They may change, expire or not work for every account or region, and are not guaranteed.')+
 S('Featured and sponsored listings','Paid placements are always labelled as sponsored or featured. Paying for a placement does not change a tool\'s editorial ranking. We may decline or remove any placement, for example for misleading content.')+
 S('Third-party sites','We link to third-party websites and tools we do not control. We are not responsible for their content, products, pricing or policies.')+
 S('Acceptable use','Do not misuse the site: no scraping that harms performance, no attempts to manipulate click or submission data, and no unlawful activity.')+
 S('No warranty','The site is provided "as is" without warranties of any kind. To the extent permitted by law, we are not liable for losses arising from your use of the site or of any tool listed on it.')+
 S('Changes','We may update these terms; the date above shows the latest version.')+CONTACT),
'refund':('Refund Policy','Refund and delivery policy for our digital products (UPI / PayPal) and paid featured listings on VibeStack Rankings: when refunds apply and how to request one.',
 S('Scope','Using VibeStack Rankings is free. This policy covers our own paid digital products and paid featured or sponsored listings purchased by tool makers. Prices and terms for each placement are agreed in writing before payment.')+
 S('Before a placement goes live','If you cancel before your placement is published, you can request a full refund.')+
 S('After a placement goes live','Once a placement is live, fees are generally non-refundable, because the slot was reserved for you. If we fail to run the placement as agreed (for example it is missing for part of the period because of our error), we will extend the placement or refund the affected portion.')+
 S('Removed placements','If we remove a placement because it breaks our guidelines (for example misleading claims), any refund is at our discretion. If we remove it for our own reasons, we will refund the unused portion.')+
 S('Digital products (UPI / PayPal)','Our own products (AI kits, toolkits, prompt libraries and their included guide books) are paid digital goods. After you pay by UPI or PayPal and submit your transaction ID, we verify the payment manually, usually within 24 hours, and email a download link valid for 72 hours. If the link expires or the file does not arrive within 48 hours of payment, email us with your order ID and we will resend it. Because digital files cannot be returned, purchases are generally non-refundable once the download link has been sent; we refund in full if we cannot deliver the product, if you were charged twice, or if the file is materially different from its description (request within 7 days). For live training and setup services, you can get a full refund if you cancel before the session or work starts. Approved refunds go back to the original UPI account or PayPal.')+
 S('Affiliate purchases','Purchases you make on third-party sites through our links are handled by those companies. Refund requests for those products must go to the seller.')+
 S('How to request',f'Email <a href="mailto:{EMAIL}">{EMAIL}</a> with your placement details. We aim to reply within a few business days; approved refunds go back to the original payment method.')),
'disclaimer':('Disclaimer','VibeStack Rankings disclaimer: opinions not advice, affiliate commissions, sponsored listings labelled, promo codes not guaranteed, no warranty on accuracy.',
 S('Opinions, not advice','Content on VibeStack Rankings is for general information. It reflects our opinions and is not professional, financial, legal or security advice.')+
 S('Accuracy','We try to keep information current, but AI tools change quickly. Pricing, features and availability may be out of date; check the official source before relying on it.')+
 S('Directory listing stats','Directory listing stats (pricing, features, user counts, ratings and similar claims) are copied from each tool\'s own website, with a source link; GitHub figures come from GitHub and popularity ranks from the public Tranco list. We do not verify or estimate them.')+
 S('Affiliate disclosure','Some links are affiliate links and are tracked through /go/ redirects. We may earn a commission at no extra cost to you. Rankings are never sold.')+
 S('Sponsored and featured listings','Paid placements are always clearly labelled and do not affect editorial rankings.')+
 S('Promo codes','Promo codes and deals are not guaranteed and may expire or have conditions set by the vendor.')+
 S('Trademarks','Product names and logos belong to their owners. Their use here does not imply endorsement.')+
 S('No warranty','The site is provided "as is", without warranties. Use any listed tool at your own risk.')+CONTACT),
}

# Hostinger (aiuseflow.com) variant: PHP backend, AdSense-ready privacy policy. Enabled by make_dist.sh via LEGAL_VARIANT=hostinger.
import os as _os
NOTES={}
if _os.environ.get('LEGAL_VARIANT')=='hostinger':
  _PU='17 Oct 2026'
  NOTES['privacy']=f'<p class="sub">Last updated {_PU}. This page is a plain-language summary provided for transparency and is not legal advice.</p>'
  _A=lambda u,t=None:f'<a href="{u}" rel="noopener" target="_blank">{t or u}</a>'
  PAGES['privacy']=('Privacy Policy','How AIUseFlow handles data: accounts, product orders, first-party analytics, Google Analytics, newsletter, cookies, Google AdSense and third-party ads, and your choices.',
   S('Who we are','AIUseFlow ("we", "us") at aiuseflow.com is an independent directory of AI tools for builders, run by Suraj Kumar. The site is hosted by Hostinger.')+
   S('Data we collect',
     '<b>Accounts:</b> if you create an account we store your name, email address, a salted one-way hash of your password (Argon2id; never the password itself), your saved tools, your sign-up date and basic login-security counters, in private storage on our web server. You can delete your account and this data from the Account page at any time.',
     '<b>Orders:</b> when you buy one of our digital products we store the product, order ID, payment method (UPI or PayPal), amount, your name, email address, the transaction ID you enter, the order status and payment date, so we can verify your payment and deliver your download link. Payments happen in your UPI app or on PayPal; we never see your bank or card details.',
     '<b>Analytics events:</b> our own first-party endpoint counts clicks on outbound tool links (including /go/ links), promo impressions and clicks, promo-code and link copies, votes and product-interest clicks. Each event stores only its type, the item it relates to and a timestamp: no name, email, IP address or cookie identifier. Counts are used in aggregate to improve the site and to report to partners.',
     '<b>Newsletter:</b> if you subscribe we store your email address so we can send the newsletter, and we may use an email service provider to deliver it. You can unsubscribe at any time.',
     '<b>Security logs:</b> to prevent abuse, sign-up, login and order attempts are briefly rate-limited by IP address; these records are deleted automatically within 24 hours. Our host may also keep standard server logs.',
     '<b>Submissions and messages:</b> if you submit a tool or contact us, we keep what you send so we can respond.')+
   S('Cookies and local storage',
     '<b>Session cookie:</b> when you log in we set one first-party, HttpOnly, signed cookie (<code>vs_session</code>) that keeps you signed in. It expires after 30 days or when you log out. It is strictly necessary for accounts and is not used for advertising.',
     '<b>Analytics:</b> our first-party analytics does not set cookies. The site may use browser storage (for example session storage) to avoid counting the same promo impression twice in one visit, and to remember preferences such as the light/dark theme.',
     '<b>Google Analytics:</b> we use Google Analytics 4 (measurement ID G-CBP9BS8996) to understand aggregate traffic, such as which pages are visited and how visitors find the site. Google Analytics sets first-party cookies (<code>_ga</code> and <code>_ga_CBP9BS8996</code>) that store a random identifier to distinguish visitors; they expire after up to 2 years. Google processes this data under its own privacy policy (<a href="https://policies.google.com/privacy" rel="noopener nofollow" target="_blank">policies.google.com/privacy</a>); see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener nofollow" target="_blank">how Google uses information from sites that use its services</a>. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener nofollow" target="_blank">Google Analytics opt-out browser add-on</a> or by blocking cookies in your browser.',
     'You can clear or block cookies and site storage in your browser settings; if you block the session cookie you will not be able to stay logged in.')+
   S('Google AdSense and third-party advertising',
     'We may show ads served by Google AdSense and other third-party advertising vendors. Third-party vendors, including Google, use cookies to serve ads based on a user\'s prior visits to this website or other websites.',
     'Google\'s use of advertising cookies, including the DoubleClick cookie, enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the Internet.',
     f'You can opt out of personalised advertising by visiting Google Ads Settings at {_A("https://adssettings.google.com")}. You can also opt out of some third-party vendors\' use of cookies for personalised advertising at {_A("https://www.aboutads.info")} (www.aboutads.info/choices).',
     f'To learn how Google uses information from sites that use its services, see {_A("https://policies.google.com/technologies/partner-sites","How Google uses information from sites or apps that use our services")}. Where required (for example in the EEA and UK), we will ask for your consent before personalised ads or advertising cookies are used.')+
   S('Affiliate and third-party links','Some outbound links are affiliate links. When you click through, the destination site and any affiliate network may set their own cookies and process data under their own privacy policies, which we do not control.')+
   S('Sharing','We do not sell your personal data. We share data only with service providers needed to run the site (such as our web host, payment providers you choose, an email provider and advertising partners as described above), or where required by law.')+
   S('Retention and your choices','We keep account data until you delete your account, order records as long as needed for delivery, support and accounting, and newsletter addresses until you unsubscribe. You can ask us for access to, correction of or deletion of data we hold about you.')+
   S('Children','The site is not directed at children under 13 and we do not knowingly collect their data.')+
   S('Changes','We may update this policy; the date above shows the latest version.')+CONTACT)
