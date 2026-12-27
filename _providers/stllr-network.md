---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/stllr-network/rate-limits/stllr-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stllr-network-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.stllr.network
- group: commercial
  title: Stllr Network pricing plans
  type: Pricing
  url: https://www.stllr.network/pricing
- group: commercial
  href: https://artifacts.apis.io/stllr-network/plans/stllr-network-plans-pricing.yml
  title: Published UGC subscription and pay-per-video rate card
  type: Plans
  url: plans/stllr-network-plans-pricing.yml
- group: start
  title: ''
  type: Login
  url: https://app.stllr.network/login
- group: start
  title: ''
  type: SignUp
  url: https://app.stllr.network/signup
- group: operate
  title: ''
  type: Support
  url: https://www.stllr.network/book-a-call
- group: operate
  title: Stllr Network Help Center
  type: HelpCenter
  url: https://stllrnetwork.tawk.help/
- group: company
  title: ''
  type: Blog
  url: https://www.stllr.network/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stllr-Network
- group: company
  title: ''
  type: Careers
  url: https://stllr.freshteam.com/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stllrnetwork
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/stllrnetwork
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@stllrnetworksa
- group: other
  title: Stllr Network for Creators (iOS)
  type: iOSApp
  url: https://apps.apple.com/us/app/stllr-network-for-creators/id6446048987
- group: agent
  href: https://artifacts.apis.io/stllr-network/llms/stllr-network-llms.txt
  title: Stllr Network llms.txt (stllr.network)
  type: LLMsTxt
  url: llms/stllr-network-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stllr.network/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stllr.network/privacy-policy
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.stllr.network/return-policy
- group: auth
  href: https://artifacts.apis.io/stllr-network/security/stllr-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stllr-network-domain-security.yml
- group: other
  href: https://artifacts.apis.io/stllr-network/privacy/stllr-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stllr-network-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: 'Stllr Network runs a real first-party backend — api.stllr.network answers live /v1/ routes for the app at app.stllr.network, including a TikTok OAuth hand-off that 302s to tiktok.com/v2/auth/authorize — but it is an application backend, not a product: there is no developer program of any kind, the word "API" appears zero times across the homepage, pricing, PAYG, Premier, Remix, Agency and terms pages, every spec path on the API host returns the same JSON 404, and docs./developer./developers.stllr.network do not resolve in DNS.'
  evidence:
  - status: 404
    url: https://api.stllr.network/openapi.json
  - status: 302
    url: https://api.stllr.network/v1/tiktok/oauth
  - status: 200
    url: https://www.stllr.network/en
  - status: 200
    url: https://www.stllr.network/llms.txt
  - status: 404
    url: https://www.stllr.network/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Stllr Network is an AI-powered user-generated-content (UGC) and creator-marketing platform for the Arab world, connecting brands with a network of nano and micro content creators and influencers across categories such as beauty, entertainment, tech, lifestyle, parenting, gaming, fashion, fitness, and cooking. Its products include Remix, an AI tool that scales creator videos into multiple ad variations; Premier, a managed service that handles creator outreach and ad-campaign management; and pay-as-you-go video Packages (PAYG). The platform is brand- and consumer-facing, billed in Saudi Riyal (SAR), and sells through a fully published self-serve rate card of monthly UGC subscriptions and per-video bundles. It does not publish a public developer API, SDK, developer portal, or any API documentation: the string "API" does not appear anywhere on the marketing site. A real first-party backend does exist at api.stllr.network — the Next.js workspace at app.stllr.network calls its /v1/
  routes, including TikTok and Google OAuth hand-offs — but it is an application backend with no published contract. Stllr has, by contrast, done deliberate agent-discovery work on its marketing surface: it serves a hand-written llms.txt and a robots.txt that explicitly allows OAI-SearchBot, ChatGPT-User, PerplexityBot, Claude-SearchBot, ClaudeBot and Google-Extended. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment.'
image: https://cdn.prod.website-files.com/670e5530627adc7d7d0af0b3/68ff496a88d8e714a84367ae_image%205.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.stllr.network over HTTP; 6 tools listed.
  name: Stllr Network MCP Server
  slug: stllr-network
modified: '2026-08-12'
name: Stllr Network
nav: Providers
network: true
overview: 'Stllr Network is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content, Creators, Influencer Marketing, and User Generated Content.


  Stllr Network''s developer surface includes pricing, signup flow, support, engineering blog, and 17 more developer resources.'
plans:
- name: Stllr Network Plans Pricing
  plan_count: 6
  slug: stllr-network-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Stllr Network Rate Limits
  slug: stllr-network-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 20.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stllr-network/stllr-network-2026-09-02T160908.png
security:
- kind: domain-security
  name: Stllr Network Domain Security
  slug: stllr-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stllr-network
tags:
- Company
- Content
- Creators
- Influencer Marketing
- User Generated Content
- Artificial Intelligence
- Video
- Advertising
- Marketing
- Saudi Arabia
website: https://www.stllr.network
---
