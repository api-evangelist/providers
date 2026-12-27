---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 765
  human_in_the_loop: 17
  name: Zernio Agentic Access
  operation_count: 1413
  slug: zernio-com-agentic-access
  summary_line: 1413 operations · 765 acting · 17 human-in-the-loop
api_count: 1
apis:
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Manage account groups (collections of accounts used for cross-posting and organization).
  name: Zernio Account Groups API
  slug: zernio-com-account-groups-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Platform-specific account settings: Facebook persistent menu, Instagram ice breakers, and Telegram bot commands.'
  name: Zernio Account Settings API
  slug: zernio-com-account-settings-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Manage connected accounts: list, fetch, update, disconnect, and read account health.'
  name: Zernio Accounts API
  slug: zernio-com-accounts-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Ad accounts and operational/diagnostic reads: list accounts, account finances, change/audit log, A/B studies, high-demand periods, ad labels, DSA defaults + recommendations, and Business Managers (Met'
  name: Zernio Ad Accounts API
  slug: zernio-com-ad-accounts-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Custom audiences for targeting: customer lists (hashed upload), website + engagement + lookalike audiences, and reusable saved-targeting presets. Creation support varies by platform (badges show which'
  name: Zernio Ad Audiences API
  slug: zernio-com-ad-audiences-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Your own results per campaign and day (qualified leads, sales, revenue), uploaded by API or file, so rules and reports use them next to spend. Requires the Ads add-on.
  name: Zernio Ad Campaign Results API
  slug: zernio-com-ad-campaign-results-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'The advertising structure: campaigns, ad sets and ads. Create standalone campaigns/ads, boost an organic post, duplicate at any level, pause/resume, and read the full tree and timeline. Campaigns are '
  name: Zernio Ad Campaigns API
  slug: zernio-com-ad-campaigns-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Staged ad changes. Send a supported ad write with `stage: true` and it is validated and stored instead of applied. Read the change to see its before/after diff, confirm it to apply it, or discard it. '
  name: Zernio Ad Changes API
  slug: zernio-com-ad-changes-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Creative assets: the standalone creative library (create/reuse/rename), the ad-account image library (list + base64 upload), rendered ad previews, and product catalogs for Advantage+/dynamic ads. Meta'
  name: Zernio Ad Creatives API
  slug: zernio-com-ad-creatives-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Measurement: cached aggregate analytics per ad/campaign, plus live Meta Graph insight queries (arbitrary fields, breakdowns, filtering, attribution windows) and async report runs. Requires the Ads add'
  name: Zernio Ad Insights API
  slug: zernio-com-ad-insights-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Competitor and market research over the public ad archives (Meta Ad Library, LinkedIn Ad Library), searched with the customer's own connected token. Requires the Ads add-on.
  name: Zernio Ad Library API
  slug: zernio-com-ad-library-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Rules that check campaigns, ad sets, ads, Google keywords or Google search terms on a schedule and pause, reactivate, rebudget or notify when their metrics cross a threshold. Requires the Ads add-on.
  name: Zernio Ad Rules API
  slug: zernio-com-ad-rules-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Targeting discovery: search interests/behaviors/geo/demographics, estimate reach, and (LinkedIn) bid pricing and supply forecasts. Feeds the targeting fields on create. Requires the Ads add-on.'
  name: Zernio Ad Targeting API
  slug: zernio-com-ad-targeting-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Post and account analytics across platforms (insights, demographics, follower history, best time to post, content decay, and aggregated metrics).
  name: Zernio Analytics API
  slug: zernio-com-analytics-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Create, list, and revoke API keys used to authenticate requests. **Resource groups.** A key can opt out of any of the fifteen groups via `disabledResourceGroups` at creation: publishing, engagement, m'
  name: Zernio API Keys API
  slug: zernio-com-api-keys-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'One API for every automation: ad rules that check ads on a schedule, event automations that run when something happens in Zernio, and scheduled automations that check posts. Each has a `trigger`, the '
  name: Zernio Automations API
  slug: zernio-com-automations-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Manage blogs and blog articles on connected accounts. Currently supported for Shopify accounts (scopes read_content and write_content). Blogs are the containers; articles are the posts inside them. Al
  name: Zernio Blogs API
  slug: zernio-com-blogs-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Show your business name, logo and reason for calling on the callee''s phone instead of a bare number. Steps: register the business, create a caller identity (name, logo, call reasons, references), pass'
  name: Zernio Branded Calling API
  slug: zernio-com-branded-calling-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Platform-agnostic broadcast campaigns. Send bulk messages to contacts via any inbox platform. WhatsApp broadcasts use templates; other platforms use generic messages.
  name: Zernio Broadcasts API
  slug: zernio-com-broadcasts-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Provision and operate Meta Business Agent, Meta''s own AI agent, on a connected WhatsApp number without the merchant opening Business Manager. You can: - check eligibility and setup state - create the '
  name: Zernio Business Agent API
  slug: zernio-com-business-agent-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Calendars, events, RSVPs, free/busy and cross-account availability for connected Google and Microsoft accounts. Connect with `scopes=calendar`.
  name: Zernio Calendar API
  slug: zernio-com-calendar-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Unified call history across every number you own: WhatsApp Business Calling and regular phone (PSTN) calls in one list, newest first, without fanning out one request per number. Each row carries `chan'
  name: Zernio Calls API
  slug: zernio-com-calls-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'The API changelog (https://docs.zernio.com/changelog) as data: the entries the `api.changelog.published` webhook announces, newest first, for agents that automate against API changes and need to back-'
  name: Zernio Changelog API
  slug: zernio-com-changelog-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Comment-to-DM growth automations. Set up keyword triggers on Instagram/Facebook so commenters automatically receive a DM. Scope per post or account-wide (omit `platformPostId` to match comments on eve
  name: Zernio Comment Automations API
  slug: zernio-com-comment-automations-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Unified inbox API for managing comments on posts across all connected accounts. Supports commenting on third-party posts for platforms that allow it (YouTube, X, Reddit, Bluesky, Threads). All endpoin
  name: Zernio Comments API
  slug: zernio-com-comments-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'One API over every connected store: write against it once and it works for each supported platform. **Platforms:** Shopify, and WooCommerce on self-hosted WordPress sites (a connected WordPress accoun'
  name: Zernio Commerce API
  slug: zernio-com-commerce-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: OAuth and credential flows for connecting accounts, plus per-platform selection steps (Facebook pages, Pinterest boards, LinkedIn organizations, Google Business Profile locations, etc.).
  name: Zernio Connect API
  slug: zernio-com-connect-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: List and revoke the OAuth clients (AI assistants and MCP connectors) authorized on the account. Connector tokens resolve against the same resource-group registry as API keys, but there is no way to na
  name: Zernio Connected Apps API
  slug: zernio-com-connected-apps-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Cross-platform contact management (CRM). Contacts are unified identities linked to platform-specific channels (phone, IGSID, etc.). Created automatically when messages arrive, or manually via API.
  name: Zernio Contacts API
  slug: zernio-com-contacts-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read or change whether your team stores message, comment, lead, post and call content. With zero content retention, Zernio keeps identifiers and metadata only and webhooks are the only copy of the con
  name: Zernio Content Retention API
  slug: zernio-com-content-retention-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'The free Conversion Leak Report as data: scan any public URL for ad-platform conversion tracking and score how much conversion signal it leaks to ad blockers, browser limits and short cookie windows b'
  name: Zernio Conversion Audit API
  slug: zernio-com-conversion-audit-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Server-side Conversions API: send + adjust conversion events (with hashed matching and consent/LDU forwarding), read Event Match Quality, and manage conversion destinations (pixels/datasets) and their'
  name: Zernio Conversions API
  slug: zernio-com-conversions-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Pay creators for verified performance. A campaign sets the economics (CPM, per post or pool), a budget and the platforms. Creators join through an invite link, connect their accounts read-only and sub
  name: Zernio Creator Campaigns API
  slug: zernio-com-creator-campaigns-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'The pages a creator uses behind a campaign link: read the campaign, join, connect accounts, submit posts and set up payouts. **Auth:** no API key. The `token` in the path (an open invite token or a pa'
  name: Zernio Creator Portal API
  slug: zernio-com-creator-portal-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'One API over the connected CRM: search, read, create and update people, log activities, list and update deals, and list owners. The same requests and objects work for HubSpot and Salesforce; each oper'
  name: Zernio CRM API
  slug: zernio-com-crm-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Custom field definitions for contacts. Define fields (text, number, date, boolean, select) that can be set on any contact for segmentation and personalization.
  name: Zernio Custom Fields API
  slug: zernio-com-custom-fields-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Discord-specific endpoints for managing webhook identity (display name and avatar), switching channels, and listing guild channels.
  name: Zernio Discord API
  slug: zernio-com-discord-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read, send and organize mail in connected Google, Microsoft and IMAP mailboxes. Connect Google or Microsoft with `scopes=email`, or any mailbox with `GET /v1/connect/email`.
  name: Zernio Email API
  slug: zernio-com-email-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Report a bug, a missing feature or a docs gap straight from your integration. Built for AI agents: when an agent hits something the API cannot do, it can say so here in a structured way instead of fai'
  name: Zernio Feedback API
  slug: zernio-com-feedback-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Google Drive and OneDrive files of a connected account: list, download, upload, folders, rename, move, trash and share links. Connect with `scopes=files`. Attach a file to a post as `{ fileId, account'
  name: Zernio Files API
  slug: zernio-com-files-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read and update Google Business Profile attributes.
  name: Zernio GMB Attributes API
  slug: zernio-com-gmb-attributes-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read and update Google Business Profile food menus.
  name: Zernio GMB Food Menus API
  slug: zernio-com-gmb-food-menus-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read and update Google Business Profile location details.
  name: Zernio GMB Location Details API
  slug: zernio-com-gmb-location-details-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Manage Google Business Profile media (photos and videos): list, upload, and delete.'
  name: Zernio GMB Media API
  slug: zernio-com-gmb-media-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Manage Google Business Profile place action links (booking, ordering, reservations, etc.).
  name: Zernio GMB Place Actions API
  slug: zernio-com-gmb-place-actions-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Google Business Profile reviews: list reviews and reply to them.'
  name: Zernio GMB Reviews API
  slug: zernio-com-gmb-reviews-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read and replace the services a Google Business Profile location offers.
  name: Zernio GMB Services API
  slug: zernio-com-gmb-services-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Verify a Google Business Profile location: read its verification state, fetch the available methods, start a verification and complete it with the code Google sends.'
  name: Zernio GMB Verifications API
  slug: zernio-com-gmb-verifications-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Two-way iMessage on provider-provisioned senders. Order or register a sender on a profile, then send and receive through the inbox conversation endpoints (''platform: imessage'').'
  name: Zernio I Message API
  slug: zernio-com-imessage-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Inbox messaging analytics: message volume, a day by hour heatmap, source breakdown, response times, top accounts and per-conversation stats. Requires Inbox addon.'
  name: Zernio Inbox Analytics API
  slug: zernio-com-inbox-analytics-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Instagram-specific read endpoints: list a connected account''s Stories and fetch per-Story insights. All endpoints require an accountId parameter identifying the Instagram-connected account.'
  name: Zernio Instagram API
  slug: zernio-com-instagram-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Generate invite tokens for adding members to a team.
  name: Zernio Invites API
  slug: zernio-com-invites-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Instant lead forms on Facebook Pages: create/list/archive forms and retrieve (or test) their leads. Meta only. Requires the Ads add-on.'
  name: Zernio Lead Gen API
  slug: zernio-com-lead-gen-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read-only access to double-entry ledger balances and entries for your team. Every operation belongs to the `money` resource group.
  name: Zernio Ledger API
  slug: zernio-com-ledger-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Resolve LinkedIn organization and person mentions for use in posts.
  name: Zernio LinkedIn Mentions API
  slug: zernio-com-linkedin-mentions-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Publishing logs for transparency and debugging. Each log includes the platform API endpoint, HTTP status code, request/response bodies, duration, and retry attempts. Logs are automatically deleted aft
  name: Zernio Logs API
  slug: zernio-com-logs-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Upload and presign media (images, videos, documents) for use in posts.
  name: Zernio Media API
  slug: zernio-com-media-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Unified inbox API for managing mentions across connected accounts. Currently supports LinkedIn organization mentions. Requires Inbox addon.
  name: Zernio Mentions API
  slug: zernio-com-mentions-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Unified inbox API for managing conversations and direct messages across all connected accounts. All endpoints aggregate data from multiple accounts in a single API call. Requires Inbox addon.
  name: Zernio Messages API
  slug: zernio-com-messages-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Click-to-message and click-to-call destination ads: WhatsApp (CTWA), Messenger, Instagram Direct, and Call ads. Meta only. Requires the Ads add-on.'
  name: Zernio Messaging Ads API
  slug: zernio-com-messaging-ads-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'One endpoint per entity (posts, accounts, insights, inbox, ads, campaigns and ad accounts) to read metrics with the same parameters: a scope, a date window, metrics, granularity and groupBy. `GET /v1/'
  name: Zernio Metrics API
  slug: zernio-com-metrics-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Buy and manage phone numbers. A phone number is a platform-independent unit; WhatsApp, SMS, and Voice are features you enable on it. Purchase, search inventory, complete country KYC, and release numbe
  name: Zernio Phone Numbers API
  slug: zernio-com-phone-numbers-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Create, schedule, list, update, and delete posts across all connected accounts.
  name: Zernio Posts API
  slug: zernio-com-posts-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Manage the Meta Commerce catalogs behind catalog (dynamic product) ads: catalogs, products, batch product writes, feeds and feed uploads, and product sets. Requires the Ads add-on.'
  name: Zernio Product Catalogs API
  slug: zernio-com-product-catalogs-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Deprecated: use the Commerce endpoints (`/v1/commerce/products`), which return the same catalog in the platform-neutral shape with prices that carry their currency. These endpoints keep working with t'
  name: Zernio Products API
  slug: zernio-com-products-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Manage profiles (named groups of accounts).
  name: Zernio Profiles API
  slug: zernio-com-profiles-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Manage posting-queue time slots and preview the upcoming queue.
  name: Zernio Queue API
  slug: zernio-com-queue-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Branded, verified RCS messaging. Each agent is a sender with your name, logo, banner and verified tick, owned by a vetted company (brand). The US is self-serve end to end; in other markets our team fi
  name: Zernio RCS API
  slug: zernio-com-rcs-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Fixed-price reserved (Reach & Frequency) buying: quote a prediction, reserve price + inventory, and buy via a RESERVED campaign. Meta only. Requires the Ads add-on.'
  name: Zernio Reach and Frequency API
  slug: zernio-com-reach-and-frequency-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Search Reddit posts and browse subreddit feeds. Organic Reddit is temporarily unavailable: Reddit has blocked third-party apps from its API, so Reddit posting, messages, analytics and the Reddit endpo'
  name: Zernio Reddit Search API
  slug: zernio-com-reddit-search-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Unified inbox API for managing reviews on Facebook Pages and Google Business Profile accounts. All endpoints aggregate data from multiple accounts in a single API call. Requires Inbox addon.
  name: Zernio Reviews API
  slug: zernio-com-reviews-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Drip campaign sequences. Send a series of messages to enrolled contacts with configurable delays between steps. Supports auto-exit on reply or unsubscribe.
  name: Zernio Sequences API
  slug: zernio-com-sequences-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Slack-specific endpoints for a connected Slack workspace, such as listing its members.
  name: Zernio Slack API
  slug: zernio-com-slack-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'SMS/MMS on your numbers: enable SMS on a number, send messages, validate recipient numbers, export STOP opt-outs, and complete the US carrier registration (10DLC or toll-free) required before US traff'
  name: Zernio SMS API
  slug: zernio-com-sms-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Get help from the Zernio Support Assistant without leaving your code. Ask about a post, a connected account or a profile in your workspace, and the assistant looks into it and answers. **How it works:'
  name: Zernio Support Assistant API
  slug: zernio-com-support-assistant-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Short links on a tracking site that send each click to one of up to 10 landing pages, split by weight, and carry a postback URL that affiliate and ad networks call server to server when a click conver
  name: Zernio Tracking links API
  slug: zernio-com-tracking-links-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Manage the platform measurement tag: the thing you create, install on a website, send events to, and target ads against. Currently Meta-only, where it is a Pixel. Requires the Ads add-on. The surface '
  name: Zernio Tracking Tags API
  slug: zernio-com-tracking-tags-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Fund a balance by card, then transfer money to payees (creators, ad accounts) through Zernio. The dashboard calls this your Balance. Requires usage-based billing. Every operation belongs to the `money
  name: Zernio Treasury API
  slug: zernio-com-treasury-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'X-specific engagement endpoints for retweeting, bookmarking, and following. Rate limits: 50 requests per 15-min window per user. Retweets share the 300/3hr creation limit with tweet creation.'
  name: Zernio Twitter Engagement API
  slug: zernio-com-twitter-engagement-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Usage and metering. `GET /v1/usage` is dual-mode: - Bare calls return the plan / quota snapshot (back-compat, same as `/v1/usage-stats`). - Calls with `range` / `granularity` params return usage METER'
  name: Zernio Usage API
  slug: zernio-com-usage-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Read the authenticated user and team members.
  name: Zernio Users API
  slug: zernio-com-users-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Pre-flight validation endpoints. Check post content, character limits, media URLs, and subreddit existence before publishing.
  name: Zernio Validate API
  slug: zernio-com-validate-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Managed one-time passcodes (OTP) for phone verification. Two calls handle the whole lifecycle: create a verification (we generate the code, deliver it by SMS from a phone number on your account, and s'
  name: Zernio Verify API
  slug: zernio-com-verify-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Regular phone (PSTN) calling on your numbers. - Enable voice on a number and route inbound calls to your own AI voice agent (Vapi/Retell), a phone, or a SIP endpoint. - Voicemail, business-hours routi
  name: Zernio Voice API
  slug: zernio-com-voice-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Incoming webhook deliveries sent by Zernio to your configured endpoint URL.
  name: Zernio Webhook Events API
  slug: zernio-com-webhook-events-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Configure webhooks for real-time notifications, from the dashboard (Settings → Webhooks) or via this API. **Events:** - Posts: `post.scheduled`, `post.published`, `post.failed`, `post.partial`, `post.'
  name: Zernio Webhooks API
  slug: zernio-com-webhooks-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Voice calling over the WhatsApp Business API: enable/disable calling on a number, configure call hours and permissions, and place or list calls. All endpoints require an accountId parameter identifyin'
  name: Zernio WhatsApp Calling API
  slug: zernio-com-whatsapp-calling-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: WhatsApp Flows let you build native interactive forms, surveys, and booking experiences inside WhatsApp. Flows are created in DRAFT status, populated with a Flow JSON definition, then published for se
  name: Zernio WhatsApp Flows API
  slug: zernio-com-whatsapp-flows-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Deprecated namespace: phone numbers moved to `/v1/phone-numbers` (a number is platform-independent; WhatsApp is one feature on it). These aliases keep working with the same contracts, but new integrat'
  name: Zernio WhatsApp Phone Numbers API
  slug: zernio-com-whatsapp-phone-numbers-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Shared WhatsApp sandbox: a Zernio-owned WhatsApp number every user can test against without provisioning their own. Send the verified sandbox template to phones you activate via a reply-based verifica'
  name: Zernio WhatsApp Sandbox API
  slug: zernio-com-whatsapp-sandbox-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Browse Meta's pre-approved WhatsApp template library. Use these read-only lookups to discover library templates you can import as your own message templates. All endpoints require an accountId paramet
  name: Zernio WhatsApp Templates API
  slug: zernio-com-whatsapp-templates-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: Branching conversation automations. An inbound message matches a workflow's trigger and walks a directed graph of nodes (send message, wait for reply, condition, set variable, delay, webhook, handoff,
  name: Zernio Workflows API
  slug: zernio-com-workflows-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: 'Create and manage the workspaces you belong to, and mint an API key for each. A workspace holds its own profiles, accounts, posts, keys and billing, so a product can keep one workspace per customer: c'
  name: Zernio Workspaces API
  slug: zernio-com-workspaces-api
- baseURL: https://zernio.com/api
  baseurl_source: declared
  description: WhatsApp Business API. Template, business profile, and phone number endpoints. All endpoints require an accountId parameter identifying the WhatsApp-connected account.
  name: Zernio Whats App API
  slug: zernio-com-whats-app-api
artifact_total: 115
asyncapis:
- description: ''
  name: Zernio Com Webhooks
  slug: zernio-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/zernio-com/agentic-access/zernio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zernio-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zernio-com/rate-limits/zernio-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zernio-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zernio-com/plans/zernio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zernio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/rules/zernio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zernio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/json-ld/zernio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zernio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zernio-com/vocabulary/zernio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zernio-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zernio-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/asyncapi/zernio-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zernio-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/data-model/zernio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zernio-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/conventions/zernio-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zernio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/conventions/zernio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zernio-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zernio-com/authentication/zernio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zernio-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/errors/zernio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zernio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zernio-com/conformance/zernio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zernio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zernio-com/llms/zernio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zernio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zernio-com/mcp/zernio-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zernio-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zernio-com/well-known/zernio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zernio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zernio-com/hosts/zernio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zernio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zernio-com/vendors/zernio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zernio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zernio.com/tos
- group: operate
  title: ''
  type: Roadmap
  url: https://requests.zernio.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zernio.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://zernio.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://zernio.com/press
- group: start
  title: ''
  type: Login
  url: https://zernio.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zernio.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://zernio.com/blog
- group: auth
  href: https://artifacts.apis.io/zernio-com/security/zernio-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zernio-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zernio-com/security/zernio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zernio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zernio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zernio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zernio.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zernio.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zernio.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.zernio.com/support-assistant
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zernio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zernio-dev
created: '2026-11-29'
description: Zernio provides a marketing infrastructure platform for agents and creators, offering APIs that enable integration across social, blog, messaging, voice, and advertising channels. Developers can use the creator APIs to connect accounts, verify views, and pay creators, while the agent APIs allow building marketing programs, managing campaigns, and accessing analytics across dozens of networks from a single integration point.
image: https://zernio.com/opengraph-image.png?v=4
json_schemas:
- name: Ad
  property_count: 38
  slug: zernio-com-ad
- name: ConversionEvent
  property_count: 13
  slug: zernio-com-conversion-event
- name: CtwaAdRequestBody
  property_count: 76
  slug: zernio-com-ctwa-ad-request-body
- name: LinkedInAdsPlatformData
  property_count: 17
  slug: zernio-com-linked-in-ads-platform-data
- name: TargetingSpec
  property_count: 33
  slug: zernio-com-targeting-spec
- name: WorkflowNode
  property_count: 5
  slug: zernio-com-workflow-node
jsonld:
- class_count: 120
  name: Zernio Com Context
  property_count: 602
  slug: zernio-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zernio.com.
  name: Zernio MCP Server
  slug: zernio-com-mcp-yml
modified: '2026-11-29'
name: Zernio
nav: Providers
network: true
overview: 'Zernio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 94 APIs, including Account Groups API, Account Settings API, Accounts API, and 91 more. Tagged areas include Marketing Infrastructure, Social Media API, Advertising API, Communication API, and Creator Tools.


  The Zernio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zernio''s developer surface includes authentication, pricing, changelog, engineering blog, documentation, API reference, getting-started guide, and 30 more developer resources.'
plans:
- name: Zernio Plans Pricing
  plan_count: 5
  slug: zernio-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Zernio Rate Limits
  slug: zernio-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Zernio API Rules
  rule_count: 65
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 18
  slug: zernio-com-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 66.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.93
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 1.1
      total: 94
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Zernio Authentication
  slug: zernio-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zernio Domain Security
  slug: zernio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zernio Trust Center
  slug: zernio-com-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: zernio-com-add-funds-and-receipt
  slug: zernio-com-add-funds-and-receipt
  url: https://artifacts.apis.io/zernio-com/skills/zernio-com-add-funds-and-receipt.md
- name: zernio-com-create-and-invoice-draft-order
  slug: zernio-com-create-and-invoice-draft-order
  url: https://artifacts.apis.io/zernio-com/skills/zernio-com-create-and-invoice-draft-order.md
- name: zernio-com-create-contact-and-log-activity
  slug: zernio-com-create-contact-and-log-activity
  url: https://artifacts.apis.io/zernio-com/skills/zernio-com-create-contact-and-log-activity.md
- name: zernio-com-list-and-view-account
  slug: zernio-com-list-and-view-account
  url: https://artifacts.apis.io/zernio-com/skills/zernio-com-list-and-view-account.md
- name: zernio-com-manage-webhook-settings
  slug: zernio-com-manage-webhook-settings
  url: https://artifacts.apis.io/zernio-com/skills/zernio-com-manage-webhook-settings.md
slug: zernio-com
tags:
- Marketing Infrastructure
- Social Media API
- Advertising API
- Communication API
- Creator Tools
- Agent Platforms
website: https://zernio.com/
---
