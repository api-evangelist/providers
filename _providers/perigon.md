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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Perigon Agentic Access
  operation_count: 45
  slug: perigon-agentic-access
  summary_line: 45 operations · 18 acting
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server (Streamable HTTP, with an SSE variant) exposing Perigon news search, analytics and monitor tools to AI clients. Authenticates with a Perigon API key as a be
  name: Perigon MCP Server
  slug: perigon-mcp
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: These endpoints enable semantic search beyond traditional keyword matching, content summarization, and advanced information retrieval across articles
  name: Perigon AI & Advanced Search API
  phrasing_intents:
  - id: search-summarizer
    intent: Summarize news coverage matching filters
    question: Can I get one AI-written summary of all recent news about a topic instead of reading every article?
  phrasing_ops: 1
  slug: perigon-ai-advanced-search-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Manage contact points used to deliver monitor notifications. Contact points define where and how monitor events are delivered (e.g. webhooks). Only WEBHOOK contact points can be created and managed vi
  name: Perigon Contact Points API
  phrasing_intents:
  - id: list-contact-points
    intent: List notification contact points
    question: Which contact points does my organization have set up for alerts?
  - id: create-contact-point
    intent: Create a webhook contact point
    question: How do I register a webhook so Perigon can send me monitor notifications?
  - id: get-contact-point
    intent: Get a contact point's details
    question: What webhook URL is configured on a particular contact point?
  - id: delete-contact-point
    intent: Delete a contact point
    question: What happens to a contact point that already has notification history when I delete it?
  - id: update-contact-point
    intent: Update a contact point
    question: Can I change the webhook URL on an existing contact point?
  phrasing_ops: 5
  slug: perigon-contact-points-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Manage AI Monitors — configurable monitors that continuously scan news content for topics, entities, and events of interest. Monitors run asynchronously and emit structured events and AI-generated sum
  name: Perigon Monitors API
  phrasing_intents:
  - id: list-monitors-api
    intent: List AI news monitors
    question: Which AI monitors does my organization have running?
  - id: create-monitor-api
    intent: Create an AI news monitor
    question: How do I set up an AI monitor that watches the news for a specific signal?
  - id: get-monitor-api
    intent: Get a monitor's configuration
    question: What objective and query is a given monitor configured with?
  - id: archive-monitor-api
    intent: Archive a monitor
    question: How do I retire a monitor so it stops showing up in my list?
  - id: update-monitor-api
    intent: Edit a monitor's settings
    question: Can I change the query or objective of a monitor I already created?
  - id: activate-monitor-api
    intent: Activate a monitor
    question: How do I turn on a draft or paused monitor so it starts processing news?
  - id: list-monitor-events-api
    intent: List events a monitor detected
    question: What matching articles or events has my monitor detected?
  - id: list-monitor-newsletters-api
    intent: List a monitor's newsletter digests
    question: Where can I read the newsletter digests my monitor has produced?
  phrasing_ops: 10
  slug: perigon-monitors-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Endpoints for accessing news articles and stories
  name: Perigon News & Stories API
  phrasing_intents:
  - id: search-articles
    intent: Search news articles
    question: How do I search news articles by keyword, source and date range?
  - id: submit-article-refresh-job
    intent: Queue articles for a background refresh
    question: How do I ask for updated data on a batch of articles I already have?
  - id: get-article-refresh-job
    intent: Check an article refresh job's status
    question: Is my article refresh job finished yet?
  - id: peek-article-refresh
    intent: Peek at cached refreshed article data
    question: Can I see already-cached refreshed article data without starting a new job?
  - id: search-stories
    intent: Search clustered news stories
    question: How can I follow an evolving news story rather than individual articles?
  - id: get-story-history
    intent: Get a story's past versions and changelog
    question: How has a news story's summary changed over time?
  - id: get-story-counts
    intent: Count stories over time
    question: How many news stories about a topic appeared each day this month?
  - id: vector-search-articles
    intent: Semantic search over recent news
    question: Can I search news with a natural-language question instead of keywords?
  phrasing_ops: 8
  slug: perigon-news-stories-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Manage custom source groups for organizing and filtering news sources. Source groups allow grouping domains together for use in search queries and monitors.
  name: Perigon Source Groups API
  phrasing_intents:
  - id: list-source-groups
    intent: List source groups
    question: Which source groups can I use, including public ones?
  - id: create-source-group
    intent: Create a source group of domains
    question: How do I bundle a set of news domains into my own source group?
  - id: resolve-source-groups
    intent: Resolve source group names
    question: If my private source group shares a name with a public one, which does a name lookup return?
  - id: get-source-group
    intent: Get a source group by ID
    question: What domains are in one of my source groups?
  - id: delete-source-group
    intent: Delete a source group
    question: How do I remove a source group my organization owns?
  - id: update-source-group
    intent: Update a source group
    question: Can I add or change the domains in an existing source group?
  phrasing_ops: 6
  slug: perigon-source-groups-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Additional endpoints for metadata and related information
  name: Perigon Supplemental Endpoints API
  phrasing_intents:
  - id: search-companies
    intent: Search tracked companies
    question: Can I look up a company by its stock ticker or domain?
  - id: search-journalists
    intent: Search journalists
    question: How can I find journalists who cover a specific topic?
  - id: get-journalist-by-id
    intent: Get a journalist's profile
    question: Can I get more detail on a journalist using the ID from an article?
  - id: search-people
    intent: Search known people
    question: How do I look up a public figure mentioned in the news?
  - id: search-sources
    intent: Search media sources
    question: Which news outlets are available, and can I filter them by country?
  - id: search-topics
    intent: Browse available news topics
    question: What topics can I filter news by?
  phrasing_ops: 6
  slug: perigon-supplemental-endpoints-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: The Utilities API from Perigon — 1 operation(s) for utilities.
  name: Perigon Utilities API
  phrasing_intents:
  - id: get-limits
    intent: Check API usage and rate limits
    question: How many requests have I used this period and when does the counter reset?
  phrasing_ops: 1
  slug: perigon-utilities-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Manage watchlists of people and companies for use with monitors. Watchlists can contain up to 100 combined entities and are used to track mentions across news content.
  name: Perigon Watchlists API
  phrasing_intents:
  - id: list-watchlists
    intent: List watchlists
    question: Which watchlists of people and companies can I use?
  - id: create-watchlist
    intent: Create a watchlist of people and companies
    question: How do I build a watchlist of executives and companies to track?
  - id: resolve-watchlists
    intent: Resolve watchlist names
    question: If a private watchlist and a public one share a name, which does a lookup by name return?
  - id: get-watchlist
    intent: Get a watchlist by ID
    question: Who is on a particular watchlist?
  - id: delete-watchlist
    intent: Delete a watchlist
    question: Why can't I delete a watchlist that active monitors use?
  - id: update-watchlist
    intent: Update a watchlist
    question: Can I add companies to a watchlist I already made?
  phrasing_ops: 6
  slug: perigon-watchlists-api
- baseURL: https://api.perigon.io
  baseurl_source: declared
  description: Endpoints for searching ingested Wikipedia content. Provides keyword and filtered search capabilities along with vector-based semantic search across Wikipedia pages.
  name: Perigon Wikipedia API
  phrasing_intents:
  - id: vector-search-wikipedia
    intent: Semantic search over Wikipedia
    question: Can I ask a natural-language question and get the most relevant Wikipedia sections?
  - id: search-wikipedia
    intent: Search and filter Wikipedia pages
    question: How do I keyword-search Wikipedia pages by title or text?
  phrasing_ops: 2
  slug: perigon-wikipedia-api
artifact_total: 25
asyncapis:
- description: ''
  name: Perigon Webhooks
  slug: perigon-webhooks
common:
- group: other
  href: https://artifacts.apis.io/perigon/capabilities/perigon-capability-edges.yml
  title: Perigon Business Capability Map
  type: CapabilityMap
  url: capabilities/perigon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/perigon/agentic-access/perigon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perigon-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/perigon/rate-limits/perigon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perigon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perigon/plans/perigon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perigon-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/perigon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perigon/asyncapi/perigon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/perigon-webhooks.yml
- group: design
  href: https://artifacts.apis.io/perigon/data-model/perigon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perigon-data-model.yml
- group: operate
  href: https://artifacts.apis.io/perigon/changelog/perigon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perigon-changelog.yml
- group: design
  href: https://artifacts.apis.io/perigon/conventions/perigon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perigon-conventions.yml
- group: auth
  href: https://artifacts.apis.io/perigon/authentication/perigon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perigon-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://perigon.io/api-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.perigon.io/
- group: design
  href: https://artifacts.apis.io/perigon/lifecycle/perigon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perigon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/perigon/errors/perigon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perigon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perigon/conformance/perigon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perigon-conformance.yml
- group: other
  href: https://artifacts.apis.io/perigon/overlays/perigon-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/perigon-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/perigon/llms/perigon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perigon-llms.txt
- group: build
  href: https://artifacts.apis.io/perigon/mcp/perigon-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/perigon-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/perigon/mcp/perigon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perigon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/perigon/well-known/perigon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perigon-well-known.yml
- group: build
  href: https://artifacts.apis.io/perigon/packages/perigon-packages.yml
  title: ''
  type: SDKs
  url: packages/perigon-packages.yml
- group: build
  href: https://artifacts.apis.io/perigon/packages/perigon-packages.yml
  title: ''
  type: Packages
  url: packages/perigon-packages.yml
- group: auth
  href: https://artifacts.apis.io/perigon/security/perigon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perigon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perigon.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://perigon.io/docs/api/intro
- group: docs
  title: ''
  type: Documentation
  url: https://perigon.io/docs/api/intro
- group: docs
  title: ''
  type: APIReference
  url: https://perigon.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://perigon.io/docs/api/getting-started
- group: operate
  title: ''
  type: Support
  url: https://perigon.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://perigon.io/docs/api/faqs
- group: company
  title: ''
  type: Blog
  url: https://perigon.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://perigon.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goperigon
- group: commercial
  title: ''
  type: Pricing
  url: https://perigon.io/products/pricing/apis
- group: start
  title: ''
  type: SignUp
  url: https://perigon.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perigon.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perigon.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goperigon
- group: other
  title: ''
  type: Playground
  url: https://perigon.io/sandbox
- group: commercial
  href: https://artifacts.apis.io/perigon/terms/perigon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/perigon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/perigon/privacy/perigon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perigon-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/perigon/deprecation/perigon-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/perigon-deprecation-policy.yml
- group: docs
  href: https://artifacts.apis.io/perigon/ai-preferences/perigon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/perigon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/perigon/data-license/perigon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/perigon-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/goperigon/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://perigon.io/.well-known/agent-skills/index.json
created: '2026-09-20'
description: Perigon is a real-time global news data and intelligence platform. It provides structured, enriched news data from 200,000+ sources worldwide through REST APIs — articles, clustered stories, AI search summaries, semantic vector search, sources, companies, people, journalists, topics and Wikipedia — plus Signals, an AI-driven monitoring product with monitors, watchlists, contact points and signed webhooks. Perigon publishes an OpenAPI description, a hosted remote MCP server, official TypeScript, Python and Go SDKs, Agent Skills, and an API versioning and deprecation policy.
finops:
- has_sources: true
  method: derived
  name: Perigon Finops
  primary_unit: subscription
  service_category: ''
  slug: perigon-finops
  template: false
image: https://perigon.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.perigon.io requiring an API key; 28 tools listed.
  name: Perigon MCP Server
  slug: io-perigon-mcp
modified: '2026-09-20'
name: Perigon
nav: Providers
network: true
overview: 'Perigon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI & Advanced Search API, Contact Points API, Monitors API, and 7 more. Tagged areas include Company, News, Media Monitoring, Search, and Artificial Intelligence.


  The Perigon catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Perigon''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, FAQ, and 39 more developer resources.'
plans:
- name: Perigon Plans Pricing
  plan_count: 4
  slug: perigon-plans-pricing
- name: Perigon Price Estimates
  plan_count: 0
  slug: perigon-price-estimates
random_paper: 36
rate_limits:
- limit_count: 6
  name: Perigon Rate Limits
  slug: perigon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Perigon API Rules
  rule_count: 72
  severity_counts:
    error: 59
    hint: 0
    info: 5
    warn: 8
  slug: perigon-rules
score:
  band: exemplar
  composite: 71.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.16
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 70.9
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 81.0
  previous_composite: 71.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/perigon/perigon-2026-10-11T112505.png
security:
- kind: authentication
  name: Perigon Authentication
  slug: perigon-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Perigon Domain Security
  slug: perigon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: perigon-build-watchlist-and-source-group
  slug: perigon-build-watchlist-and-source-group
  url: https://artifacts.apis.io/perigon/skills/perigon-build-watchlist-and-source-group.md
- name: perigon-check-usage-and-keys
  slug: perigon-check-usage-and-keys
  url: https://artifacts.apis.io/perigon/skills/perigon-check-usage-and-keys.md
- name: perigon-create-monitor-with-webhook
  slug: perigon-create-monitor-with-webhook
  url: https://artifacts.apis.io/perigon/skills/perigon-create-monitor-with-webhook.md
- name: perigon-search-news-and-stories
  slug: perigon-search-news-and-stories
  url: https://artifacts.apis.io/perigon/skills/perigon-search-news-and-stories.md
- name: perigon-semantic-search-and-summarize
  slug: perigon-semantic-search-and-summarize
  url: https://artifacts.apis.io/perigon/skills/perigon-semantic-search-and-summarize.md
slug: perigon
tags:
- Company
- News
- Media Monitoring
- Search
- Artificial Intelligence
- Data
- MCP
- Webhook
website: https://perigon.io/
---
