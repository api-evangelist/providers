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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: socially-run Agentic Access
  operation_count: 30
  slug: socially-run-agentic-access
  summary_line: 30 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The open-source datasets behind username search and what their licenses ask of you.
  name: socially-run Attributions API
  phrasing_intents:
  - id: get_attributions_get
    intent: List the projects socially is built on
    question: Which open source projects is socially built on?
  phrasing_ops: 1
  slug: socially-run-attributions-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: 'The deep run: a full username sweep with the details each site exposes, delivered as one report.'
  name: socially-run Dossiers API
  phrasing_intents:
  - id: create_dossier_post
    intent: Build a dossier for a username
    question: Can I get a full report on a person's claimed profiles across social sites?
  phrasing_ops: 1
  slug: socially-run-dossiers-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Find which services an email address is registered on. Paid plans, after accepting the acceptable-use policy.
  name: socially-run Emails API
  phrasing_intents:
  - id: lookup_email_post
    intent: Find where an email address is registered
    question: Which websites has a given email address already signed up on?
  phrasing_ops: 1
  slug: socially-run-emails-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Follow, page through, stream and cancel the asynchronous searches.
  name: socially-run Jobs API
  phrasing_intents:
  - id: get_job_get
    intent: Check a lookup job's status and hits
    question: Has my lookup job finished yet, and how many sites did it find?
  - id: list_job_hits_get
    intent: Page through a lookup job's hits
    question: Which sites did my lookup job answer, and what did each answer?
  - id: cancel_job_post
    intent: Cancel a lookup job
    question: How do I stop a lookup job that is still running?
  phrasing_ops: 3
  slug: socially-run-jobs-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Which platforms and strategies are healthy, degraded or down at this moment.
  name: socially-run Platforms API
  phrasing_intents:
  - id: list_platforms_get
    intent: List supported platforms and their capabilities
    question: Which social platforms can I look up profiles and posts on?
  phrasing_ops: 1
  slug: socially-run-platforms-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: 'Read one public post by URL: caption, media type, counts where the platform shows them.'
  name: socially-run Posts API
  phrasing_intents:
  - id: lookup_post_post
    intent: Look up a public social media post
    question: Can I read the caption and author of a public Instagram post by URL?
  phrasing_ops: 1
  slug: socially-run-posts-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Read a public profile on Instagram, TikTok, YouTube, LinkedIn, X, Facebook, GitHub or a website, one at a time or in a batch, and aggregate the batch into one intelligence report.
  name: socially-run Profiles API
  phrasing_intents:
  - id: aggregate_intelligence_post
    intent: Turn profile reads into social intelligence
    question: Can I compare engagement and sentiment across profiles I already read?
  - id: lookup_profile_post
    intent: Look up a public profile
    question: Can I read a public profile on Instagram, TikTok, YouTube or LinkedIn by URL?
  - id: get_profile_get
    intent: Get a public profile by platform and handle
    question: Can I get a public profile by its platform and handle in the URL?
  - id: lookup_profiles_batch_post
    intent: Look up up to ten profiles at once
    question: Can I look up ten profiles in one call?
  phrasing_ops: 4
  slug: socially-run-profiles-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Turn a URL or @handle into a platform and a canonical handle. Free, no lookup happens.
  name: socially-run Resolve API
  phrasing_intents:
  - id: resolve_target_post
    intent: Resolve a URL or handle to its canonical form
    question: Does this profile link resolve to a canonical URL on the platform?
  phrasing_ops: 1
  slug: socially-run-resolve-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Find videos, popular reels, hashtag posts and news about a subject.
  name: socially-run Search API
  phrasing_intents:
  - id: search_youtube_get
    intent: Search YouTube videos on a topic
    question: Which YouTube videos are creators publishing about a given subject?
  - id: search_news_get
    intent: Search news stories about a subject
    question: What is the press saying about a subject right now?
  - id: search_instagram_get
    intent: Search Instagram's popular reels on a topic
    question: What popular Instagram reels exist on a given topic?
  - id: search_tiktok_get
    intent: Search TikTok videos by word or hashtag
    question: What TikTok videos exist about a word or hashtag?
  - id: search_instagram_hashtag_get
    intent: Search Instagram posts under a hashtag
    question: What posts exist under a given hashtag on Instagram?
  - id: search_github_get
    intent: Search GitHub repositories, users or trending projects
    question: How do I find trending GitHub repositories in a language?
  phrasing_ops: 6
  slug: socially-run-search-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: What is trending right now on Google and YouTube, by country.
  name: socially-run Trending API
  phrasing_intents:
  - id: list_trending_get
    intent: Read what is trending in a country
    question: What is trending on Google and YouTube in a country right now?
  phrasing_ops: 1
  slug: socially-run-trending-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Credits charged this month, split by kind and by API key.
  name: socially-run Usage API
  phrasing_intents:
  - id: get_usage_get
    intent: Check credit usage and plan limits
    question: How many credits have I used this month?
  phrasing_ops: 1
  slug: socially-run-usage-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Search one username across thousands of sites (a fast top-200 pass or the full database) and browse the site list.
  name: socially-run Usernames API
  phrasing_intents:
  - id: search_username_post
    intent: Search a username across the web
    question: Is a handle taken on Instagram, TikTok and YouTube?
  - id: list_username_sites_get
    intent: List sites a username search covers
    question: Which sites does a username search sweep, and how much is each hit worth?
  phrasing_ops: 2
  slug: socially-run-usernames-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: Read a web page as clean text and structured data, or fetch its Open Graph card.
  name: socially-run Web API
  phrasing_intents:
  - id: read_website_post
    intent: Read a public web page
    question: Can I get the readable text and images from a public web page?
  - id: fetch_og_post
    intent: Get a page's Open Graph card
    question: What title, description and image does a page publish in its Open Graph card?
  phrasing_ops: 2
  slug: socially-run-web-api
- baseURL: https://api.socially.run/v1
  baseurl_source: declared
  description: 'One signed-event endpoint per account: set it, test-fire it, rotate its secret, read its delivery log.'
  name: socially-run Webhooks API
  phrasing_intents:
  - id: get_webhook_get
    intent: Get my webhook endpoint
    question: What URL is my webhook endpoint pointing at?
  - id: set_webhook_put
    intent: Register a webhook endpoint
    question: How do I start receiving events at my own HTTPS URL?
  - id: delete_webhook_delete
    intent: Remove my webhook endpoint
    question: How do I stop events being sent to my endpoint for good?
  - id: test_webhook_post
    intent: Send a test event to my webhook
    question: Can I check my webhook URL and signature verification without waiting for a real job?
  - id: list_webhook_deliveries_get
    intent: List recent webhook deliveries
    question: Why might a webhook event never have arrived?
  phrasing_ops: 5
  slug: socially-run-webhooks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/socially-run/capabilities/socially-run-capability-edges.yml
  title: socially-run Business Capability Map
  type: CapabilityMap
  url: capabilities/socially-run-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/socially-run/agentic-access/socially-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/socially-run-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/socially-run/rate-limits/socially-run-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/socially-run-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/socially-run/plans/socially-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socially-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/socially-run/rules/socially-run-rules.yml
  title: ''
  type: Spectral
  url: rules/socially-run-rules.yml
- group: design
  href: https://artifacts.apis.io/socially-run/json-ld/socially-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/socially-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/socially-run/vocabulary/socially-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/socially-run-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/socially-run/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/socially-run/data-model/socially-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/socially-run-data-model.yml
- group: auth
  href: https://artifacts.apis.io/socially-run/authentication/socially-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/socially-run-authentication.yml
- group: design
  href: https://artifacts.apis.io/socially-run/errors/socially-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/socially-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/socially-run/conformance/socially-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/socially-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/socially-run/llms/socially-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socially-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/socially-run/well-known/socially-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socially-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/socially-run/hosts/socially-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socially-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/socially-run/vendors/socially-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socially-run-vendors.yml
- group: build
  href: https://artifacts.apis.io/socially-run/packages/socially-run-packages.yml
  title: ''
  type: SDKs
  url: packages/socially-run-packages.yml
- group: build
  href: https://artifacts.apis.io/socially-run/packages/socially-run-packages.yml
  title: ''
  type: Packages
  url: packages/socially-run-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.yourapp.com/hooks/socially
- group: auth
  href: https://artifacts.apis.io/socially-run/security/socially-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socially-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socially.run/
- group: docs
  title: ''
  type: Documentation
  url: https://socially.run/docs/en
- group: docs
  title: ''
  type: APIReference
  url: https://socially.run/docs/en
- group: start
  title: ''
  type: GettingStarted
  url: https://socially.run/en/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://socially.run/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socially.run/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socially.run/en/privacy
- group: commercial
  href: https://artifacts.apis.io/socially-run/terms/socially-run-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/socially-run-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/socially-run/privacy/socially-run-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/socially-run-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/socially-run/eligibility/socially-run-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/socially-run-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/socially-run/data-license/socially-run-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/socially-run-data-license.yml
created: '2026-10-31'
description: Entregue ao seu agente de IA ou ao seu backend os dados públicos de Instagram, TikTok, YouTube, LinkedIn, X, Facebook, GitHub e qualquer página da web em JSON. Uma chave para MCP, SDK, REST e console.
finops:
- has_sources: true
  method: derived
  name: socially-run Finops
  primary_unit: ''
  service_category: ''
  slug: socially-run-finops
  template: true
image: https://socially.run/og/home.png
jsonld:
- class_count: 1
  name: Socially Run Context
  property_count: 1
  slug: socially-run-context
layout: provider
modified: '2026-10-31'
name: socially-run
nav: Providers
network: true
overview: 'socially-run publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Attributions API, Dossiers API, Emails API, and 11 more. Tagged areas include Social Media, Data API, JSON, MCP, and AI Agents.


  The socially-run catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  socially-run''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: socially-run Plans Pricing
  plan_count: 4
  slug: socially-run-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: socially-run Rate Limits
  slug: socially-run-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: socially-run API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 2
  slug: socially-run-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.31
  coverage:
    artifact_dirs: 38
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 58.9
    developer_ergonomics: 57.4
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/socially-run/socially-run-2026-11-03T143428.png
security:
- kind: authentication
  name: socially-run Authentication
  slug: socially-run-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: socially-run Domain Security
  slug: socially-run-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: resolve
  slug: socially-run-resolve
  url: https://artifacts.apis.io/socially-run/skills/socially-run-resolve.md
slug: socially-run
tags:
- Social Media
- Data API
- JSON
- MCP
- AI Agents
website: https://socially.run/
---
