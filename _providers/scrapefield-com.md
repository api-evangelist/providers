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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: scrapefield-com Agentic Access
  operation_count: 52
  slug: scrapefield-com-agentic-access
  summary_line: 52 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  description: The Account API from scrapefield-com — 3 operation(s) for account.
  name: scrapefield-com Account API
  phrasing_intents:
  - id: getAccount
    intent: Check my balance and limits
    question: How much credit do I have left on my account?
  - id: listUsage
    intent: List my usage ledger
    question: What has my account been charged for recently?
  - id: startSignup
    intent: Start an account signup for someone
    question: How do I get an API key for the person I work for?
  - id: pollSignup
    intent: Check whether the person approved
    question: Has the person I asked to approve me actually approved?
  phrasing_ops: 4
  slug: scrapefield-com-account-api
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  conformant_ops: 3
  description: The Catalogue API from scrapefield-com — 3 operation(s) for catalogue.
  name: scrapefield-com Catalogue API
  phrasing_intents:
  - id: listEndpoints
    intent: List every endpoint and its cost
    question: What does each endpoint cost and what does it return?
  - id: listErrors
    intent: List every error code and how to fix it
    question: What does each error code mean and how do I fix it?
  - id: getStatus
    intent: Check whether each endpoint is working
    question: Is every endpoint up and running right now?
  phrasing_ops: 3
  slug: scrapefield-com-catalogue-api
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  description: The Google Maps API from scrapefield-com — 5 operation(s) for google maps.
  name: scrapefield-com Google Maps API
  phrasing_intents:
  - id: search_places
    intent: Search Google Maps for businesses and places
    question: How do I find coffee shops in a city using Google Maps?
  - id: get_place
    intent: Get a full Google Maps place listing
    question: How do I get the full listing for one Google Maps place?
  - id: get_place_reviews
    intent: Get the reviews of a Google Maps place
    question: How do I pull the customer reviews for a place?
  - id: get_place_photos
    intent: Get the photos on a Google Maps place
    question: How do I get the photos posted on a place's Google listing?
  - id: get_place_posts
    intent: Get a place's owner posts on Google Maps
    question: How do I see what a business owner posted on their Google listing?
  phrasing_ops: 5
  slug: scrapefield-com-google-maps-api
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  description: The Instagram API from scrapefield-com — 6 operation(s) for instagram.
  name: scrapefield-com Instagram API
  phrasing_intents:
  - id: get_instagram_profile
    intent: Look up an Instagram profile
    question: How do I get the bio and follower count of an Instagram account?
  - id: get_instagram_posts
    intent: Get recent posts from an Instagram profile
    question: What are the latest posts and Reels from an Instagram creator?
  - id: get_instagram_post
    intent: Get one Instagram post or Reel
    question: How do I fetch a single Instagram post by its shortcode?
  - id: get_instagram_comments
    intent: Get comments on an Instagram post
    question: Can I read the comments on an Instagram post for social listening?
  - id: get_instagram_hashtag
    intent: Get recent posts for a hashtag
    question: What posts are using a particular Instagram hashtag right now?
  - id: search_instagram_accounts
    intent: Search Instagram accounts
    question: How do I find Instagram accounts by keyword when I don't have a username?
  phrasing_ops: 6
  slug: scrapefield-com-instagram-api
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  description: The TikTok API from scrapefield-com — 8 operation(s) for tiktok.
  name: scrapefield-com Tik Tok API
  phrasing_intents:
  - id: get_tiktok_profile
    intent: Get a TikTok profile
    question: How many followers does a TikTok creator have?
  - id: get_tiktok_followers
    intent: List a TikTok account's followers
    question: Who is following a TikTok account?
  - id: get_tiktok_videos
    intent: Get recent videos from a TikTok profile
    question: What videos has a TikTok creator posted recently?
  - id: get_tiktok_video
    intent: Get one TikTok video
    question: How many likes did a single TikTok video get?
  - id: get_tiktok_comments
    intent: Get comments on a TikTok video
    question: What are the comments on a TikTok video?
  - id: search_tiktok
    intent: Search TikTok videos, users or hashtags
    question: What videos are trending for a keyword?
  - id: get_tiktok_trending
    intent: Get trending videos in a country
    question: What videos are trending in the US right now?
  - id: search_tiktok_ads
    intent: Search the TikTok Ad Library
    question: What ads is a brand running in the Ad Library?
  phrasing_ops: 8
  slug: scrapefield-com-tiktok-api
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  description: The X API from scrapefield-com — 8 operation(s) for x.
  name: scrapefield-com X API
  phrasing_intents:
  - id: get_x_profile
    intent: Get an X account profile
    question: How many followers does a Twitter/X account have?
  - id: get_x_posts
    intent: Get an account's latest X posts
    question: What are the newest posts from an account?
  - id: get_x_post
    intent: Get one X post
    question: How do I read a single tweet by its URL?
  - id: get_x_replies
    intent: Get replies to an X post
    question: Who replied to a particular tweet?
  - id: get_x_retweeters
    intent: Get who reposted an X post
    question: Which accounts reposted a given tweet?
  - id: get_x_followers
    intent: Get an account's followers or following
    question: Who follows an account, or who does it follow?
  - id: search_x
    intent: Search X
    question: Can I search X for a brand or campaign?
  - id: get_x_community
    intent: Get an X community
    question: What are the rules of an X community?
  phrasing_ops: 8
  slug: scrapefield-com-x-api
- baseURL: https://api.scrapefield.com/v1
  baseurl_source: declared
  description: The Linked In API from scrapefield-com — 18 operation(s) for linked in.
  name: scrapefield-com Linked In API
  phrasing_intents:
  - id: get_linkedin_profile
    intent: Get a person's LinkedIn profile
    question: How do I pull a full LinkedIn profile by URL?
  - id: get_linkedin_company
    intent: Get a company's LinkedIn page
    question: How do I get a company's description, website and industry from its LinkedIn URL?
  - id: get_linkedin_employee_stats
    intent: Count a company's people by location, title and school
    question: How many people at a company live in a given city or work in a given role?
  - id: get_linkedin_company_people
    intent: List the people at a company
    question: Who works at a company, by its LinkedIn company id?
  - id: search_linkedin_people
    intent: Find people by name, title or company
    question: How do I find a person by their name, title or company?
  - id: search_linkedin_services
    intent: Find people who offer a service
    question: How do I find people who offer web design or bookkeeping on LinkedIn?
  - id: search_linkedin_companies
    intent: Search companies on LinkedIn
    question: How do I find LinkedIn companies by name or keyword?
  - id: get_linkedin_posts
    intent: Get a person's or company's recent posts
    question: How do I get the recent posts from a person or company?
  phrasing_ops: 18
  slug: scrapefield-com-linked-in-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/scrapefield-com/capabilities/scrapefield-com-capability-edges.yml
  title: scrapefield-com Business Capability Map
  type: CapabilityMap
  url: capabilities/scrapefield-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scrapefield-com/agentic-access/scrapefield-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapefield-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scrapefield-com/rate-limits/scrapefield-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapefield-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapefield-com/plans/scrapefield-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapefield-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scrapefield-com/rules/scrapefield-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrapefield-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scrapefield-com/json-ld/scrapefield-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrapefield-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrapefield-com/vocabulary/scrapefield-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrapefield-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scrapefield-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scrapefield-com/data-model/scrapefield-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrapefield-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scrapefield-com/changelog/scrapefield-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrapefield-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/scrapefield-com/security/scrapefield-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scrapefield-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrapefield-com/authentication/scrapefield-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapefield-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scrapefield-com/errors/scrapefield-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrapefield-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrapefield-com/conformance/scrapefield-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrapefield-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrapefield-com/llms/scrapefield-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrapefield-com-llms.txt
- group: build
  href: https://artifacts.apis.io/scrapefield-com/mcp/scrapefield-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scrapefield-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scrapefield-com/mcp/scrapefield-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrapefield-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scrapefield-com/well-known/scrapefield-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scrapefield-com-security.txt
- group: auth
  href: https://artifacts.apis.io/scrapefield-com/well-known/scrapefield-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scrapefield-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/scrapefield-com/well-known/scrapefield-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrapefield-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrapefield-com/hosts/scrapefield-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrapefield-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrapefield-com/vendors/scrapefield-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrapefield-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://scrapefield.com/status
- group: start
  title: ''
  type: SignUp
  url: https://api.scrapefield.com/v1/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://scrapefield.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://scrapefield.com/changelog
- group: auth
  href: https://artifacts.apis.io/scrapefield-com/security/scrapefield-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scrapefield-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrapefield-com/security/scrapefield-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapefield-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrapefield.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scrapefield.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://scrapefield.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://scrapefield.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scrapefield.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrapefield.com/privacy
- group: other
  title: ''
  type: SignIn
  url: https://scrapefield.com/login
- group: operate
  title: ''
  type: Contact
  url: https://scrapefield.com/contact
- group: commercial
  href: https://artifacts.apis.io/scrapefield-com/terms/scrapefield-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scrapefield-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scrapefield-com/privacy/scrapefield-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scrapefield-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scrapefield-com/eligibility/scrapefield-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scrapefield-com-eligibility.yml
created: '2026-10-31'
description: ScrapeField provides a unified API to scrape data from multiple platforms including Google Maps, LinkedIn, Instagram, TikTok, and X (formerly Twitter). The service abstracts the complexities of each platform, handling proxies, browsers, and retries to deliver clean JSON responses. It offers a credit‑based pricing model, refunds for failed calls, and guarantees that credits never expire. The platform is designed for developers and AI agents needing reliable, anonymized access to social and location data.
finops:
- has_sources: true
  method: derived
  name: scrapefield-com Finops
  primary_unit: ''
  service_category: ''
  slug: scrapefield-com-finops
  template: true
image: https://scrapefield.com/og?p=%2F
json_schemas:
- name: google_maps_place
  property_count: 22
  slug: scrapefield-com-google-maps-place
- name: instagram_post
  property_count: 19
  slug: scrapefield-com-instagram-post
- name: linkedin_activity
  property_count: 7
  slug: scrapefield-com-linkedin-activity
- name: linkedin_post
  property_count: 14
  slug: scrapefield-com-linkedin-post
- name: linkedin_profile
  property_count: 17
  slug: scrapefield-com-linkedin-profile
- name: meta
  property_count: 8
  slug: scrapefield-com-meta
- name: tiktok_ad
  property_count: 12
  slug: scrapefield-com-tiktok-ad
- name: tiktok_comment
  property_count: 8
  slug: scrapefield-com-tiktok-comment
- name: tiktok_hashtag
  property_count: 4
  slug: scrapefield-com-tiktok-hashtag
- name: tiktok_profile
  property_count: 11
  slug: scrapefield-com-tiktok-profile
- name: tiktok_video
  property_count: 18
  slug: scrapefield-com-tiktok-video
- name: x_post
  property_count: 12
  slug: scrapefield-com-x-post
jsonld:
- class_count: 31
  name: Scrapefield Com Context
  property_count: 191
  slug: scrapefield-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at scrapefield.com.
  name: scrapefield-com MCP Server
  slug: scrapefield-com-mcp-yml
modified: '2026-10-31'
name: scrapefield-com
nav: Providers
network: true
overview: 'scrapefield-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Catalogue API, Google Maps API, and 4 more. Tagged areas include Data, Web Scraping, Social Media, and Automation.


  The scrapefield-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  scrapefield-com''s developer surface includes changelog, authentication, signup flow, getting-started guide, API reference, documentation, pricing, and 32 more developer resources.'
plans:
- name: scrapefield-com Plans Pricing
  plan_count: 5
  slug: scrapefield-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: scrapefield-com Rate Limits
  slug: scrapefield-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: scrapefield-com API Rules
  rule_count: 19
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 5
  slug: scrapefield-com-rules
score:
  band: strong
  composite: 61.9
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
    base: 60.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.86
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 67.0
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 48.1
    discoverability: 76.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/scrapefield-com/scrapefield-com-2026-11-03T142837.png
security:
- kind: authentication
  name: scrapefield-com Authentication
  slug: scrapefield-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: scrapefield-com Domain Security
  slug: scrapefield-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: scrapefield-com Vulnerability Disclosure
  slug: scrapefield-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-places
  slug: scrapefield-com-search_places
  url: https://artifacts.apis.io/scrapefield-com/skills/scrapefield-com-search_places.md
slug: scrapefield-com
tags:
- Data
- Web Scraping
- Social Media
- Automation
website: https://scrapefield.com/
---
