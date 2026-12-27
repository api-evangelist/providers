---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans/signal-ai-plans-pricing.yml
  - https://signal-ai.com/solutions/api
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: 'The Affinity API endpoints allow API users to leverage the power of the Signal AI Knowledge Graph, derived from billions of documents and updated regularly. The Signal AI Knowledge Graph consists of: '
  name: Signal AI Affinity API
  phrasing_intents:
  - id: post-affinity
    intent: Explore connections between concepts over time
    question: How do I see how a company's topic affinity changed month by month?
  phrasing_ops: 1
  slug: signal-ai-affinity-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Categories API from Signal AI — 2 operation(s) for categories.
  name: Signal AI Categories API
  phrasing_intents:
  - id: get-categories-iptc
    intent: List IPTC media topics categories
    question: What media topics categories does IPTC cover?
  - id: get-category-iptc
    intent: Get one IPTC media topics category
    question: What does a specific IPTC media topics category cover?
  phrasing_ops: 2
  slug: signal-ai-categories-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Content Metrics API from Signal AI — 1 operation(s) for content metrics.
  name: Signal AI Content Metrics API
  phrasing_intents:
  - id: get-metrics
    intent: Get aggregated news coverage metrics
    question: How much news coverage has a company received over time?
  phrasing_ops: 1
  slug: signal-ai-content-metrics-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Content Search API from Signal AI — 2 operation(s) for content search.
  name: Signal AI Content Search API
  phrasing_intents:
  - id: search-documents
    intent: Search Signal AI's indexed content
    question: How do I find news articles about a company's latest earnings?
  - id: get-document
    intent: Get a document by id
    question: How do I fetch the full text of one document?
  phrasing_ops: 2
  slug: signal-ai-content-search-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Entities API from Signal AI — 2 operation(s) for entities.
  name: Signal AI Entities API
  phrasing_intents:
  - id: find-entities
    intent: Search trained entities by name
    question: Can I find an entity by name in the trained entity database?
  - id: get-entity
    intent: Get a trained entity by id
    question: How do I fetch one trained entity by its id?
  phrasing_ops: 2
  slug: signal-ai-entities-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: 'The Events API endpoint identifies significant clusters of news coverage about entities and topics of interest, allowing users to easily identify news events that could impact them or their business, '
  name: Signal AI Events API
  phrasing_intents:
  - id: get-event-by-hash
    intent: Look up an event by hash
    question: How do I get the details of a single event when I have its hash?
  - id: search-events
    intent: Search events
    question: How do I find events that match certain criteria?
  phrasing_ops: 2
  slug: signal-ai-events-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from Signal AI — 1 operation(s) for openapi.json.
  name: Signal AI Openapi.json API
  phrasing_intents:
  - id: get-spec
    intent: Get the OpenAPI specification
    question: Where is the OpenAPI spec for the Signal AI API?
  phrasing_ops: 1
  slug: signal-ai-openapi-json-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Publication sources API from Signal AI — 3 operation(s) for publication sources.
  name: Signal AI Publication sources API
  phrasing_intents:
  - id: get-source-locations
    intent: List countries where publications are published
    question: Which countries have publication sources available?
  - id: find-sources
    intent: Search publication sources
    question: How do I find a newspaper or news site by name?
  - id: get-source
    intent: Get a publication source
    question: How do I look up one publication source by id?
  phrasing_ops: 3
  slug: signal-ai-publication-sources-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Risk Events API from Signal AI — 3 operation(s) for risk events.
  name: Signal AI Risk Events API
  phrasing_intents:
  - id: risk-events-search
    intent: Search significant risk events from news
    question: What happened in the news that could impact a company's risk?
  - id: risk-events-definitions
    intent: List risk event definitions
    question: What kinds of risk events does Signal AI detect?
  - id: risk-events-scores
    intent: Score a cohort for risk events
    question: How exposed is a company to a particular risk over a date range?
  phrasing_ops: 3
  slug: signal-ai-risk-events-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: The Topics API from Signal AI — 2 operation(s) for topics.
  name: Signal AI Topics API
  phrasing_intents:
  - id: get-topic
    intent: Get an AI trained topic
    question: What does a particular AI trained topic contain?
  - id: find-topics
    intent: Search AI trained topics by name
    question: Which AI trained topics match a keyword?
  phrasing_ops: 2
  slug: signal-ai-topics-api
- baseURL: https://api.signal-ai.com
  baseurl_source: declared
  description: 'Organisation administration for the Signal AI API. `GET /users` returns all users in the organisation of the authenticated API credential, and requires a credential carrying the `manage-organisation` '
  name: Signal AI Organisation API
  phrasing_intents:
  - id: list-users
    intent: List users in my organisation
    question: Who are the users in my organisation?
  phrasing_ops: 1
  slug: signal-ai-organisation-api
artifact_total: 33
collections:
- collection_type: open
  name: Signal AI Affinity API
  slug: open-signal-ai-affinity-api
- collection_type: open
  name: Signal AI Affinity Categories API
  slug: open-signal-ai-categories-api
- collection_type: open
  name: Signal AI Affinity Content Metrics API
  slug: open-signal-ai-content-metrics-api
- collection_type: open
  name: Signal AI Affinity Content Search API
  slug: open-signal-ai-content-search-api
- collection_type: open
  name: Signal AI Affinity Entities API
  slug: open-signal-ai-entities-api
- collection_type: open
  name: Signal AI Affinity Events API
  slug: open-signal-ai-events-api
- collection_type: open
  name: Signal AI Affinity Openapi.json API
  slug: open-signal-ai-openapi-json-api
- collection_type: open
  name: Signal AI Organisation API
  slug: open-signal-ai-organisation-api
- collection_type: open
  name: Signal AI Affinity Publication sources API
  slug: open-signal-ai-publication-sources-api
- collection_type: open
  name: Signal AI Affinity Risk Events API
  slug: open-signal-ai-risk-events-api
- collection_type: open
  name: Signal AI Affinity Topics API
  slug: open-signal-ai-topics-api
common:
- group: other
  href: https://artifacts.apis.io/signal-ai/capabilities/signal-ai-capability-edges.yml
  title: Signal AI Business Capability Map
  type: CapabilityMap
  url: capabilities/signal-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://signal-ai.com
- group: auth
  href: https://artifacts.apis.io/signal-ai/security/signal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signal-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/signal-ai/authentication/signal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signal-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signal-ai/scopes/signal-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/signal-ai-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signal-ai.com/solutions/api
- group: docs
  title: ''
  type: Documentation
  url: https://api.signal-ai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://signal-ai.com/insights
- group: operate
  title: ''
  type: Support
  url: https://signal-ai.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.signal-ai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signal-ai.com/legal-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signal-ai.com/legal-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://signalai.statuspage.io
- group: agent
  href: https://artifacts.apis.io/signal-ai/llms/signal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signal-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/signal-ai/well-known/signal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signal-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/signal-ai/mcp/signal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signal-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/signal-ai/overlays/signal-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/signal-ai-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/signal-ai/conformance/signal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signal-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/signal-ai/lifecycle/signal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/signal-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/signal-ai/lifecycle/signal-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/signal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/signal-ai/conventions/signal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/signal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/signal-ai/data-model/signal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signal-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/signal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/signal-ai/packages/signal-ai-packages.yml
  title: ''
  type: Packages
  url: packages/signal-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/signal-ai/errors/signal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signal-ai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/signal-ai/rate-limits/signal-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/signal-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/signal-ai/plans/signal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signal-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/signal-ai/changelog/signal-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/signal-ai-changelog.yml
- group: build
  href: https://artifacts.apis.io/signal-ai/mcp/signal-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/signal-ai-tool-crosswalk.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.signal-ai.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/signal-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/signal-ai/signal-api-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/signal-ai/signal-api-tools#getting-started-with-the-signal-ai-api
created: '2026-07-17'
description: Signal AI (Signal Media Ltd) is an AI-powered reputation and risk intelligence platform that turns the world's largest real-time dataset of global news, social, broadcast and regulatory content into actionable insight. Its proprietary AIQ framework understands, enriches and surfaces relevant coverage across 226 markets and 120+ languages, ingesting 5.5M+ articles and labelling 100M+ entities and topics daily. The Signal AI API is an HTTP+JSON API offering programmatic access to the platform via Content Search, Content Metrics, Affinity (the Signal AI Knowledge Graph), Events, and Risk Events endpoints, secured with OAuth2 client-credentials.
finops:
- has_sources: true
  method: derived
  name: Signal AI Finops
  primary_unit: ''
  service_category: ''
  slug: signal-ai-finops
  template: true
image: https://login.signal-ai.com/auth/resources/hlcwe/login/signal/img/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.signal-ai.com over HTTP requiring OAuth; 17 tools listed.
  name: Signal AI MCP Server
  slug: signal-ai
modified: '2026-09-16'
name: Signal AI
nav: Providers
network: true
overview: 'Signal AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Affinity API, Categories API, Content Metrics API, and 8 more. Tagged areas include Company, Media Intelligence, Reputation Management, Risk Intelligence, and News.


  The Signal AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Signal AI''s developer surface includes authentication, documentation, engineering blog, support, changelog, API reference, getting-started guide, and 26 more developer resources.'
plans:
- name: Signal AI Plans Pricing
  plan_count: 0
  slug: signal-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 8
  name: Signal AI Rate Limits
  slug: signal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Signal AI API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: signal-ai-rules
scopes:
- name: Signal AI Scopes
  scope_count: 7
  slug: signal-ai-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.78
  coverage:
    artifact_dirs: 33
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 59.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 53.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/signal-ai/signal-ai-2026-08-17T081853.png
security:
- kind: authentication
  name: Signal AI Authentication
  slug: signal-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Signal AI Domain Security
  slug: signal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Signal AI knowledge-graph affinity
  slug: signal-ai-affinity
  url: https://artifacts.apis.io/signal-ai/skills/signal-ai-affinity.md
- name: Signal AI content search and metrics
  slug: signal-ai-content-search
  url: https://artifacts.apis.io/signal-ai/skills/signal-ai-content-search.md
- name: Signal AI events and risk events
  slug: signal-ai-events
  url: https://artifacts.apis.io/signal-ai/skills/signal-ai-events.md
slug: signal-ai
tags:
- Company
- Media Intelligence
- Reputation Management
- Risk Intelligence
- News
- Content Search
- Knowledge Graph
- ESG
- Artificial Intelligence
- Analytics
website: https://signal-ai.com
---
