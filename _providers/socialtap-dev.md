---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 73.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 2
  name: SocialTap Agentic Access
  operation_count: 343
  slug: socialtap-dev-agentic-access
  summary_line: 343 operations · 36 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'The account: balance, settings, usage and the credit ledger. Free.'
  name: SocialTap Account API
  slug: socialtap-dev-account-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Public Amazon products with their price, list price, seller, rating and monthly sales badge, from any Amazon marketplace. Each comes with its Best Sellers Rank, specifications, variations and images, '
  name: SocialTap Amazon API
  slug: socialtap-dev-amazon-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Create, list, update, rotate and revoke API keys: scopes, spend limits, expiry, IP allowlists. Free.'
  name: SocialTap API keys API
  slug: socialtap-dev-api-keys-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Apple Music tracks (songs and music videos) with ISRC, composer and audio formats, and albums with their tracklist, label and UPC. Artists with bio, origin and top songs, playlists and radio stations,
  name: SocialTap Apple Music API
  slug: socialtap-dev-apple-music-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Buy credit packs and start monthly plans (Stripe Checkout), follow a purchase until its credits are added, change or cancel a plan, set up auto top-up and manage the saved card.
  name: SocialTap Billing API
  slug: socialtap-dev-billing-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Bluesky profiles with exact follower counts and the DID that survives a rename, and posts with exact likes, replies, reposts, quotes and bookmarks. Get an account's posts and the comments under
  name: SocialTap Bluesky API
  slug: socialtap-dev-bluesky-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'The docs and site themselves: feedback on a page, from readers and agents, the site''s sign-up funnel and its free tools. Free.'
  name: SocialTap Docs API
  slug: socialtap-dev-docs-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Events: what happened in the account (jobs ending, credits running low), kept for a while and delivered by webhooks.'
  name: SocialTap Events API
  slug: socialtap-dev-events-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Ads from Meta's public Ad Library, on Facebook, Instagram, Messenger, Threads and the Audience Network, with creatives, run dates and advertiser. Search ads by keyword, list an advertiser's ads, or ge
  name: SocialTap Facebook Ad Library API
  slug: socialtap-dev-facebook-ad-library-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Facebook Pages and profiles, and their posts, reels and photos with exact reaction, comment and share counts. Get a Page's exact follower count, contact details and hours, the comments and repl
  name: SocialTap Facebook API
  slug: socialtap-dev-facebook-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Facebook events with their dates, venue, hosts, categories, ticket link and going and interested counts. Get one by its link, list a Page's events or a city's, or search events by keyword.
  name: SocialTap Facebook Events API
  slug: socialtap-dev-facebook-events-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Public Facebook Marketplace listings with price, condition, description, photos, seller and delivery options. Search listings by keyword around a location with Marketplace''s own filters, and find the '
  name: SocialTap Facebook Marketplace API
  slug: socialtap-dev-facebook-marketplace-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public GitHub profiles of users and organizations, with exact follower, following and repository counts. Each comes with the name, bio, company, location, links and join date, by username, profile lin
  name: SocialTap GitHub API
  slug: socialtap-dev-github-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Ads from Google''s public Ads Transparency Center, shown on Search, YouTube, Maps, Play and Shopping: one ad with its advertiser, formats, dates and regions, an advertiser''s ads, or a website''s. Ads sh'
  name: SocialTap Google Ads Transparency Center API
  slug: socialtap-dev-google-ads-transparency-center-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Hacker News stories with exact points and comment counts, their comments in thread order, and users with exact karma and about text. A user's stories, comments and favorites, the front page and
  name: SocialTap Hacker News API
  slug: socialtap-dev-hacker-news-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Instagram profiles with exact follower counts, posts and reels with their likes and views, comments, and transcripts of reels. You also get engagement rates, stories and highlight playlists, si
  name: SocialTap Instagram API
  slug: socialtap-dev-instagram-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Background jobs and batches: many requests, or one long one, run with the synchronous path''s prices and caches.'
  name: SocialTap Jobs API
  slug: socialtap-dev-jobs-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Kick clips as posts, each with its channel, title, exact views, length, category and playback link, and the broadcast and saved video it was cut from. A clip's transcript comes from speech-to-t
  name: SocialTap Kick API
  slug: socialtap-dev-kick-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Komi creator pages with everything they show, in order: links, products with prices, discount codes, videos, music releases, podcasts and events. Each page also has its social and contact links, bio a'
  name: SocialTap Komi API
  slug: socialtap-dev-komi-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Kwai profiles with exact follower, like and post counts, and posts (short videos) with exact views, likes, comments and shares. Each video comes with its caption, publish time, length, video fi
  name: SocialTap Kwai API
  slug: socialtap-dev-kwai-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Ads from LinkedIn's public Ad Library in every format, searched by keyword, advertiser, company ID or payer and filtered by country and dates. An ad by its link or ID comes in full with its advertiser
  name: SocialTap LinkedIn Ad Library API
  slug: socialtap-dev-linkedin-ad-library-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Linkme profiles with total followers, each social account's handle and follower count, and every link on the page. The emails, phone numbers and street addresses the page lists come too, with the name
  name: SocialTap Linkme API
  slug: socialtap-dev-linkme-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Linktree profiles with every link on the page in order, each with its type, group and thumbnail, plus the social icons and contact email. Each profile also has the bio, avatar, verified badge, country
  name: SocialTap Linktree API
  slug: socialtap-dev-linktree-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Lnk.Bio profiles with every link in the list, including those the page loads as you scroll, and the social icons, emails and phone numbers. Each one also has the name, bio, picture, verified badge and
  name: SocialTap Lnk.Bio API
  slug: socialtap-dev-lnk-bio-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: The dashboard's notifications, and which ones email the owner. Free.
  name: SocialTap Notifications API
  slug: socialtap-dev-notifications-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Pillar creator pages with every link and its click count, the products, courses and bookings for sale, and the audience the media kit shows per account. Each page also has the creator's social account
  name: SocialTap Pillar API
  slug: socialtap-dev-pillar-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Pinterest pins (posts) with their pictures and videos, exact saves, reactions and comments, the link each pin points to, its board and the account that first pinned it. Profiles with exact follower, p
  name: SocialTap Pinterest API
  slug: socialtap-dev-pinterest-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Reddit posts with their upvotes, comment counts and media, comment threads with their replies, and user profiles with karma and trophies. You also get subreddits with their rules and weekly vis
  name: SocialTap Reddit API
  slug: socialtap-dev-reddit-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'The request log: every endpoint request, with its params, outcome, credits and latency, kept for a while. Free.'
  name: SocialTap Requests API
  slug: socialtap-dev-requests-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Rumble posts (videos, shorts and live streams) with views, likes and dislikes, their comments and replies, and their transcripts. Channel and user profiles, each account's uploads and engagement rate,
  name: SocialTap Rumble API
  slug: socialtap-dev-rumble-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Self-serve signup: people sign in with Google, GitHub or an email address and password, then open the dashboard; an agent gets a key its person approves (/auth.md). Free.'
  name: SocialTap Signup API
  slug: socialtap-dev-signup-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Public Snapchat profiles with their subscriber count, public Story and saved Stories. Spotlights with their video or image, exact views and likes and a transcript, plus the comments and replies under '
  name: SocialTap Snapchat API
  slug: socialtap-dev-snapchat-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: SoundCloud tracks with exact play, like, repost, comment and download counts, genre, tags, license, and the ISRC, label and UPC that labels fill in. Artists with their bio, exact follower counts and t
  name: SocialTap Sound Cloud API
  slug: socialtap-dev-soundcloud-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Spotify tracks with exact play counts, ISRC, songwriter credits and label, and artists with monthly listeners, followers and top cities. Albums with every track's plays, playlists with their followers
  name: SocialTap Spotify API
  slug: socialtap-dev-spotify-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Live endpoint health.
  name: SocialTap Status API
  slug: socialtap-dev-status-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'The account''s people: members and their roles (owner, admin, member), email invitations, leaving and handing the account over. The dashboard session only. Free.'
  name: SocialTap Team API
  slug: socialtap-dev-team-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Telegram channels, groups and bots with their subscriber or member counts, bio, links and photo. Each channel's posts with their text, media, views and reactions, newest first, or one post by its t.me
  name: SocialTap Telegram API
  slug: socialtap-dev-telegram-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Threads profiles with exact follower counts, and posts with exact likes, replies, reposts, quotes and shares. Get the comments (replies) under a post and an account's posts with their media. Se
  name: SocialTap Threads API
  slug: socialtap-dev-threads-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Ads shown in Europe from TikTok's public ad library, looked up by link or ID or searched by keyword or advertiser. Each ad has its advertiser and who paid, text, media, landing page, days shown, reach
  name: SocialTap TikTok Ad Library API
  slug: socialtap-dev-tiktok-ad-library-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public TikTok profiles with exact follower counts, videos and photo posts with their views and likes, comments and transcripts. You also get engagement rates, playlists, effects, LIVE rooms, watermark
  name: SocialTap Tik Tok API
  slug: socialtap-dev-tiktok-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public TikTok Shop products with their price, discount, variants, stock and units sold, by product link, by store or by keyword search. Reviews come with their star rating, photos and verified-purchas
  name: SocialTap TikTok Shop API
  slug: socialtap-dev-tiktok-shop-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public Twitch profiles with exact followers, links, Partner badge and whether the channel is live, with its viewer count. Videos and clips come with exact views, category, chapters and video files. Yo
  name: SocialTap Twitch API
  slug: socialtap-dev-twitch-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Webhook endpoints: signed (Standard Webhooks), retried deliveries of events.'
  name: SocialTap Webhooks API
  slug: socialtap-dev-webhooks-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Public X (formerly Twitter) profiles with exact follower counts and engagement rates, and posts with their full text, media and exact views, likes and reposts, transcripts of their videos, and the top
  name: SocialTap X API
  slug: socialtap-dev-x-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Public YouTube channel profiles with subscriber counts, and posts: any video, short or live stream with exact view, like and comment counts, or a channel''s uploads, newest or most popular first. Get a'
  name: SocialTap YouTube API
  slug: socialtap-dev-youtube-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: 'Public LinkedIn profiles of companies and members: a Page''s industry, size, headquarters and exact follower and employee counts, a member''s headline, experience, education, skills and the groups they '
  name: SocialTap Linked In API
  slug: socialtap-dev-linked-in-api
- baseURL: https://socialtap.dev
  baseurl_source: declared
  description: Truth Social profiles with exact follower counts, bio and links, and each account's posts, its Truths and ReTruths, newest first. Each post has its text, media, link card and poll, with exact reply, R
  name: SocialTap Truthsocial API
  slug: socialtap-dev-truthsocial-api
artifact_total: 66
asyncapis:
- description: ''
  name: Socialtap Dev Webhooks
  slug: socialtap-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/socialtap-dev/capabilities/socialtap-dev-capability-edges.yml
  title: SocialTap Business Capability Map
  type: CapabilityMap
  url: capabilities/socialtap-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/socialtap-dev/agentic-access/socialtap-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socialtap-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/socialtap-dev/plans/socialtap-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialtap-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/rules/socialtap-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/socialtap-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/json-ld/socialtap-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socialtap-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/socialtap-dev/vocabulary/socialtap-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socialtap-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/socialtap-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/asyncapi/socialtap-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/socialtap-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/data-model/socialtap-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socialtap-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/socialtap-dev/changelog/socialtap-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/socialtap-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/conventions/socialtap-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/socialtap-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/conventions/socialtap-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/socialtap-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/socialtap-dev/security/socialtap-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/socialtap-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialtap-dev/authentication/socialtap-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socialtap-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/errors/socialtap-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socialtap-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socialtap-dev/conformance/socialtap-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socialtap-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socialtap-dev/llms/socialtap-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialtap-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialtap-dev/mcp/socialtap-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/socialtap-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/socialtap-dev/well-known/socialtap-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialtap-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/socialtap-dev/well-known/socialtap-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialtap-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialtap-dev/hosts/socialtap-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialtap-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialtap-dev/vendors/socialtap-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialtap-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialtap.dev/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://socialtap.dev/status/
- group: start
  title: ''
  type: Sandbox
  url: https://socialtap.dev/playground/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialtap.dev/privacy/
- group: start
  title: ''
  type: Login
  url: https://socialtap.dev/signin/
- group: operate
  title: ''
  type: ChangeLog
  url: https://socialtap.dev/docs/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://socialtap.dev/docs/index
- group: docs
  title: ''
  type: APIReference
  url: https://socialtap.dev/docs/reference/
- group: auth
  href: https://artifacts.apis.io/socialtap-dev/security/socialtap-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socialtap-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialtap-dev/security/socialtap-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialtap-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialtap.dev/.well-known/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://socialtap.dev/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://socialtap.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://socialtap.dev/pricing/
- group: operate
  title: ''
  type: Support
  url: mailto:support@socialtap.dev
- group: operate
  title: ''
  type: Contact
  url: https://socialtap.dev/contact
created: '2026-11-22'
description: SocialTap provides a comprehensive social media API and scraper platform for developers and AI agents, offering access to data from Instagram, TikTok, Facebook, YouTube, Reddit, and many other networks. It enables programmatic retrieval of posts, comments, profiles, and analytics, supporting integration into apps, bots, and data pipelines.
json_schemas:
- name: AmazonSearch_productsResponse
  property_count: 3
  slug: socialtap-dev-amazon-search-products-response
- name: FacebookGroup_postsResponse
  property_count: 3
  slug: socialtap-dev-facebook-group-posts-response
- name: RedditCommentsResponse
  property_count: 3
  slug: socialtap-dev-reddit-comments-response
- name: RedditPostsResponse
  property_count: 3
  slug: socialtap-dev-reddit-posts-response
- name: RedditProfile_commentsResponse
  property_count: 3
  slug: socialtap-dev-reddit-profile-comments-response
- name: RedditSubreddit_postsResponse
  property_count: 3
  slug: socialtap-dev-reddit-subreddit-posts-response
jsonld:
- class_count: 120
  name: Socialtap Dev Context
  property_count: 369
  slug: socialtap-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at socialtap.dev.
  name: SocialTap MCP Server
  slug: socialtap-dev-mcp-yml
modified: '2026-11-22'
name: SocialTap
nav: Providers
network: true
overview: 'SocialTap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Account API, Amazon API, API keys API, and 44 more. Tagged areas include Company, Social Media, Data, and Scraper.


  The SocialTap catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SocialTap''s developer surface includes changelog, authentication, sandbox, getting-started guide, API reference, documentation, pricing, and 31 more developer resources.'
plans:
- name: SocialTap Plans Pricing
  plan_count: 7
  slug: socialtap-dev-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SocialTap API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 16
  slug: socialtap-dev-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SocialTap Authentication
  slug: socialtap-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SocialTap Domain Security
  slug: socialtap-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SocialTap Vulnerability Disclosure
  slug: socialtap-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: socialtap-dev-buy-credit-pack
  slug: socialtap-dev-buy-credit-pack
  url: https://artifacts.apis.io/socialtap-dev/skills/socialtap-dev-buy-credit-pack.md
- name: socialtap-dev-mark-notifications-read
  slug: socialtap-dev-mark-notifications-read
  url: https://artifacts.apis.io/socialtap-dev/skills/socialtap-dev-mark-notifications-read.md
- name: socialtap-dev-register-and-test-webhook
  slug: socialtap-dev-register-and-test-webhook
  url: https://artifacts.apis.io/socialtap-dev/skills/socialtap-dev-register-and-test-webhook.md
- name: socialtap-dev-run-job-and-fetch-results
  slug: socialtap-dev-run-job-and-fetch-results
  url: https://artifacts.apis.io/socialtap-dev/skills/socialtap-dev-run-job-and-fetch-results.md
slug: socialtap-dev
tags:
- Company
- Social Media
- Data
- Scraper
website: https://socialtap.dev/.well-known/apis.json
---
