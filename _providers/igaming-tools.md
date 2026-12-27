---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Free public hosted MCP server (Streamable HTTP, no API key, read-only, not metered) exposing the same iGaming dataset as 17 tools: provider search and profiles, slot search and full spec sheets, serie'
  name: iGaming Tools MCP Server
  slug: igaming-tools-mcp-server
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The demand API from iGaming Tools — 1 operation(s) for demand.
  name: iGaming Tools Demand API
  phrasing_intents:
  - id: demand_list
    intent: Search demand for slots by country
    question: Which slots are most in demand in a given country?
  phrasing_ops: 1
  slug: igaming-tools-demand-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The features API from iGaming Tools — 1 operation(s) for features.
  name: iGaming Tools Features API
  phrasing_intents:
  - id: features_list
    intent: List slot features
    question: Which slot features are available for filtering slots?
  phrasing_ops: 1
  slug: igaming-tools-features-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The jobs API from iGaming Tools — 3 operation(s) for jobs.
  name: iGaming Tools Jobs API
  phrasing_intents:
  - id: jobs_list
    intent: List iGaming vacancies
    question: Which iGaming jobs are open right now?
  - id: jobs_retrieve
    intent: Get an iGaming vacancy
    question: What does a specific iGaming job listing contain?
  - id: jobs_stats_retrieve
    intent: Get iGaming job counts
    question: How many iGaming vacancies are there approximately?
  phrasing_ops: 3
  slug: igaming-tools-jobs-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The news API from iGaming Tools — 3 operation(s) for news.
  name: iGaming Tools News API
  phrasing_intents:
  - id: news_list
    intent: List iGaming news articles
    question: Which iGaming news articles were published in English?
  - id: news_retrieve
    intent: Get an iGaming news article
    question: What does a full iGaming news article contain?
  - id: news_stats_retrieve
    intent: Get approximate iGaming news counts
    question: How many iGaming news articles are there approximately?
  phrasing_ops: 3
  slug: igaming-tools-news-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The providers API from iGaming Tools — 8 operation(s) for providers.
  name: iGaming Tools Providers API
  phrasing_intents:
  - id: providers_list
    intent: List slot providers
    question: Which slot providers are established in a given year?
  - id: providers_retrieve
    intent: Get a slot provider's profile
    question: What are the firmographics and offices of a slot provider?
  - id: providers_demand_retrieve
    intent: Get a provider's demand snapshot
    question: What is the current demand for a slot provider's slots?
  - id: providers_jobs_list
    intent: List a provider's job vacancies
    question: What jobs are open at a slot provider?
  - id: providers_news_list
    intent: List a provider's news articles
    question: What news has been published about a slot provider?
  - id: providers_slots_list
    intent: List a provider's slots
    question: Which slots does a provider publish?
  - id: providers_team_list
    intent: List a provider's key team members
    question: Who are the key people at a slot provider?
  - id: providers_ids_list
    intent: List all public provider slugs
    question: How do I reconcile deleted slot providers?
  phrasing_ops: 8
  slug: igaming-tools-providers-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The regulators API from iGaming Tools — 3 operation(s) for regulators.
  name: iGaming Tools Regulators API
  phrasing_intents:
  - id: regulators_list
    intent: List gambling regulators
    question: Which gambling regulators are licensed in the UK, Malta and Gibraltar?
  - id: regulators_retrieve
    intent: Get a regulator's profile
    question: What licensing authority and jurisdiction does a specific regulator have?
  - id: regulators_news_list
    intent: List a regulator's news articles
    question: What news articles have been published about a regulator?
  phrasing_ops: 3
  slug: igaming-tools-regulators-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The series API from iGaming Tools — 2 operation(s) for series.
  name: iGaming Tools Series API
  phrasing_intents:
  - id: series_list
    intent: List slot series (franchises)
    question: Which slot series have at least one public game?
  - id: series_retrieve
    intent: Get a slot series family summary
    question: What catalogue aggregates and distributions does a slot series have?
  phrasing_ops: 2
  slug: igaming-tools-series-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The slots API from iGaming Tools — 4 operation(s) for slots.
  name: iGaming Tools Slots API
  phrasing_intents:
  - id: slots_list
    intent: List published slots
    question: Which slots have a jackpot type of progressive?
  - id: slots_retrieve
    intent: Get a slot's full profile
    question: What RTP, volatility and layout does a specific slot have?
  - id: slots_demand_retrieve
    intent: Get a slot's search demand snapshot
    question: How has search demand for a slot trended over the last year?
  - id: slots_ids_list
    intent: Get all public slot slugs
    question: Which slot slugs are still public?
  phrasing_ops: 4
  slug: igaming-tools-slots-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The sources API from iGaming Tools — 2 operation(s) for sources.
  name: iGaming Tools Sources API
  phrasing_intents:
  - id: sources_list
    intent: List news sources
    question: Which news sources are being parsed and how many articles has each published in the last 30 days?
  - id: sources_retrieve
    intent: Get a news source's detail
    question: What is the last extraction time and article count for a news source?
  phrasing_ops: 2
  slug: igaming-tools-sources-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The stats API from iGaming Tools — 1 operation(s) for stats.
  name: iGaming Tools Stats API
  phrasing_intents:
  - id: stats_retrieve
    intent: Get aggregate iGaming stats
    question: What are the aggregate iGaming stats for the dashboard?
  phrasing_ops: 1
  slug: igaming-tools-stats-api
- baseURL: https://i-gaming.tools/api/v1
  baseurl_source: declared
  description: The themes API from iGaming Tools — 1 operation(s) for themes.
  name: iGaming Tools Themes API
  phrasing_intents:
  - id: themes_list
    intent: List slot themes
    question: Which themes are used in slot games?
  phrasing_ops: 1
  slug: igaming-tools-themes-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/igaming-tools/capabilities/igaming-tools-capability-edges.yml
  title: iGaming Tools Business Capability Map
  type: CapabilityMap
  url: capabilities/igaming-tools-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://i-gaming.tools/news/
- group: other
  href: https://artifacts.apis.io/igaming-tools/overlays/igaming-tools-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/igaming-tools-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://i-gaming.tools/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://i-gaming.tools/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://i-gaming.tools/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://i-gaming.tools/api/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://i-gaming.tools/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://i-gaming.tools/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://i-gaming.tools/register/
- group: start
  title: ''
  type: Login
  url: https://i-gaming.tools/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://i-gaming.tools/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://i-gaming.tools/privacy/
- group: agent
  href: https://artifacts.apis.io/igaming-tools/llms/igaming-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igaming-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/igaming-tools/llms/igaming-tools-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igaming-tools-docs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/igaming-tools/plans/igaming-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/igaming-tools-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/igaming-tools/rate-limits/igaming-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/igaming-tools-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/igaming-tools/conventions/igaming-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/igaming-tools-conventions.yml
- group: design
  href: https://artifacts.apis.io/igaming-tools/lifecycle/igaming-tools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/igaming-tools-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/igaming-tools/conformance/igaming-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/igaming-tools-conformance.yml
- group: auth
  href: https://artifacts.apis.io/igaming-tools/security/igaming-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igaming-tools-domain-security.yml
- group: build
  href: https://artifacts.apis.io/igaming-tools/packages/igaming-tools-packages.yml
  title: ''
  type: Packages
  url: packages/igaming-tools-packages.yml
- group: agent
  href: https://artifacts.apis.io/igaming-tools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/igaming-tools/terms/igaming-tools-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/igaming-tools-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/igaming-tools/privacy/igaming-tools-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/igaming-tools-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/igaming-tools/eligibility/igaming-tools-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/igaming-tools-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/igaming-tools/data-license/igaming-tools-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/igaming-tools-data-license.yml
created: '2026-08-30'
description: iGaming Tools (i-gaming.tools) is an independent data provider that documents online casino slot games and the industry around them. Its own automated pipeline drives headless browsers against live provider demos to extract 45+ structured fields per slot — RTP and up to 30 variants, volatility, max win, reels, bet mechanic, full paytables with per-symbol payouts and hex colours, bonus rounds, and ~21 screenshots with WebP derivatives — alongside slot providers, game series, themes, features, licensing regulators, ingested industry news, iGaming job vacancies and a computed search-demand layer. Access is a token-authenticated, read-only REST API (OpenAPI 3.0.3, 29 GET operations, cursor pagination, ETag/304, ?updated_since incremental sync with tombstone reconcile) plus a free unauthenticated hosted MCP server exposing 17 read-only tools, and two llms.txt files. It is not a casino, operator or betting service.
finops:
- has_sources: true
  method: derived
  name: iGaming Tools Finops
  primary_unit: request
  service_category: ''
  slug: igaming-tools-finops
  template: false
image: https://i-gaming.tools/media/site_assets/apple_touch_icon/2026/06/5-9b0bb4a0cfe6f9a7.png
layout: provider
mcp_servers:
- description: Probed manifest with deployment block (mode remote, endpoint https://mcp.i-gaming.tools/mcp, auth none, verified probed) and all 17 tools.
  name: iGaming Tools MCP Server
  slug: igaming-tools-mcp-server
modified: '2026-10-06'
name: iGaming Tools
nav: Providers
network: true
overview: 'iGaming Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Demand API, Features API, Jobs API, and 9 more. Tagged areas include iGaming, Online Casino, Gambling, slot games, and slot metadata.


  The iGaming Tools catalog on APIs.io includes 1 Spectral governance ruleset.


  iGaming Tools'' developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, and 21 more developer resources.'
plans:
- name: iGaming Tools Plans Pricing
  plan_count: 3
  slug: igaming-tools-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: iGaming Tools Rate Limits
  slug: igaming-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: iGaming Tools API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 8
  slug: igaming-tools-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 56.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.88
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 64.7
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 56.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/igaming-tools/igaming-tools-2026-09-02T145828.png
security:
- kind: authentication
  name: iGaming Tools Authentication
  slug: igaming-tools-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: iGaming Tools Domain Security
  slug: igaming-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Keep a local mirror of the iGaming catalog in sync
  slug: igaming-tools-incremental-catalog-sync
  url: https://artifacts.apis.io/igaming-tools/skills/igaming-tools-incremental-catalog-sync.md
- name: Analyse search demand for a market, a provider or a title
  slug: igaming-tools-market-demand-analysis
  url: https://artifacts.apis.io/igaming-tools/skills/igaming-tools-market-demand-analysis.md
- name: Build an intelligence brief on a slot studio
  slug: igaming-tools-provider-intelligence-brief
  url: https://artifacts.apis.io/igaming-tools/skills/igaming-tools-provider-intelligence-brief.md
- name: Research a slot game and its family
  slug: igaming-tools-research-a-slot
  url: https://artifacts.apis.io/igaming-tools/skills/igaming-tools-research-a-slot.md
slug: igaming-tools
tags:
- iGaming
- Online Casino
- Gambling
- slot games
- slot metadata
- gambling regulation
- Industry News
- Job
- market demand
- Analytics
- REST API
- OpenAPI
- MCP Server
- llms.txt
- LLM Tooling
- slot RTP
- paytable data
- search demand
- iGaming jobs
- agent-ready API
- read-only API
website: https://i-gaming.tools/
---
