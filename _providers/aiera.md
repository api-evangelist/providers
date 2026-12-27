---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Aiera's hosted remote Model Context Protocol server, exposing the financial research corpus to LLMs and agentic workflows as roughly three dozen specialized tools across equities and financials, index
  name: Aiera MCP Server
  slug: aiera-mcp-server
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Calendar API from Aiera — 3 operation(s) for calendar.
  name: Aiera Calendar API
  slug: aiera-calendar-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Event calendar, coverage, and estimates
  name: Aiera Calendar v2 API
  slug: aiera-calendar-v2-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: iCal calendar subscriptions
  name: Aiera Calendars v1 API
  slug: aiera-calendars-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: AieraChat
  name: Aiera Chat v1 API
  slug: aiera-chat-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Company information and lookup
  name: Aiera Companies v1 API
  slug: aiera-companies-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Company-published documents
  name: Aiera Company Docs v1 API
  slug: aiera-company-docs-v1-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Content API from Aiera — 2 operation(s) for content.
  name: Aiera Content API
  slug: aiera-content-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Corporate Activity API from Aiera — 4 operation(s) for corporate activity.
  name: Aiera Corporate Activity API
  slug: aiera-corporate-activity-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Dashboards API from Aiera — 1 operation(s) for dashboards.
  name: Aiera Dashboards API
  slug: aiera-dashboards-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Equities V2 API from Aiera — 7 operation(s) for equities v2.
  name: Aiera Equities V2 API
  slug: aiera-equities-v2-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Events API from Aiera — 3 operation(s) for events.
  name: Aiera Events API
  slug: aiera-events-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Event data and transcripts
  name: Aiera Events v2 API
  slug: aiera-events-v2-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Third-party expert insights content
  name: Aiera Expert Access v1 API
  slug: aiera-expert-access-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: SEC regulatory filings
  name: Aiera Filings v1 API
  slug: aiera-filings-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: People and speaker lookup
  name: Aiera People v1 API
  slug: aiera-people-v1-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Summaries API from Aiera — 3 operation(s) for summaries.
  name: Aiera Summaries API
  slug: aiera-summaries-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Topics API from Aiera — 6 operation(s) for topics.
  name: Aiera Topics API
  slug: aiera-topics-api
- baseURL: https://premium.aiera.com/api
  baseurl_source: declared
  description: The Transcrippets API from Aiera — 1 operation(s) for transcrippets.
  name: Aiera Transcrippets API
  slug: aiera-transcrippets-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Shareable transcript snippets
  name: Aiera Transcrippets v1 API
  slug: aiera-transcrippets-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: Organization user management
  name: Aiera User Admin v1 API
  slug: aiera-user-admin-v1-api
- baseURL: https://rest-api.aiera.com/api
  baseurl_source: contract
  description: User entitlements and permissions
  name: Aiera Users v1 API
  slug: aiera-users-v1-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/aiera/capabilities/aiera-capability-edges.yml
  title: Aiera Business Capability Map
  type: CapabilityMap
  url: capabilities/aiera-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://aiera.com/feed/
- group: other
  href: https://artifacts.apis.io/aiera/overlays/aiera-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aiera-rest-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://aiera.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rest.aiera.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rest.aiera.com/
- group: docs
  title: ''
  type: APIReference
  url: https://rest.aiera.com/docs/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://rest.aiera.com/#quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.aiera.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://aiera.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aiera-inc
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.aiera.com/auth
- group: start
  title: ''
  type: Login
  url: https://dashboard.aiera.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiera.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiera.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aiera.com/
- group: agent
  href: https://artifacts.apis.io/aiera/mcp/aiera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aiera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aiera/llms/aiera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiera-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiera/well-known/aiera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiera-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aiera/authentication/aiera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiera/scopes/aiera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiera-scopes.yml
- group: design
  href: https://artifacts.apis.io/aiera/conventions/aiera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiera-conventions.yml
- group: design
  href: https://artifacts.apis.io/aiera/lifecycle/aiera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aiera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aiera/conformance/aiera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiera-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aiera/security/aiera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiera-domain-security.yml
- group: build
  href: https://artifacts.apis.io/aiera/packages/aiera-packages.yml
  title: ''
  type: Packages
  url: packages/aiera-packages.yml
- group: build
  href: https://artifacts.apis.io/aiera/packages/aiera-packages.yml
  title: ''
  type: SDKs
  url: packages/aiera-packages.yml
- group: design
  href: https://artifacts.apis.io/aiera/components/aiera-components.yml
  title: ''
  type: Components
  url: components/aiera-components.yml
- group: operate
  href: https://artifacts.apis.io/aiera/rate-limits/aiera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aiera/plans/aiera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiera-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiera/errors/aiera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiera/data-model/aiera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiera-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/aiera/terms/aiera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiera/privacy/aiera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiera/eligibility/aiera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aiera/data-license/aiera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiera-data-license.yml
created: '2026-09-14'
description: Aiera is a New York-based financial research technology company that provides real-time and historical intelligence on public-company events. Its platform covers earnings calls, investor days, conferences and shareholder meetings with live AI transcription plus human-edited transcripts, and layers on AI-generated summaries, topic and tonal-sentiment analysis, SEC filings, company-published documents, broker research, expert-insight content (including Third Bridge) and financial news. Aiera exposes that corpus to buy-side and sell-side institutions through an entitlement-aware REST API, a hosted remote MCP server for LLM and agentic workflows, embeddable web components (AieraChat, Aieracast, EventList), and an open-source Python MCP package.
finops:
- has_sources: true
  method: derived
  name: Aiera Finops
  primary_unit: ''
  service_category: ''
  slug: aiera-finops
  template: true
image: https://aiera.com/wp-content/uploads/2025/09/aiera-default-feature.jpg
layout: provider
mcp_servers:
- description: Aiera ships a hosted remote MCP server exposing its financial research corpus — earnings calls and transcripts, calendars, equities and financials, SEC filings, company-published documents, Third Brid
  name: Aiera MCP Server
  slug: aiera-mcp-server
modified: '2026-10-06'
name: Aiera
nav: Providers
network: true
overview: 'Aiera publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Calendar API, Calendar v2 API, Calendars v1 API, and 19 more. Tagged areas include Financial Research, Earnings Calls, Transcripts, SEC Filings, and Market Data.


  The Aiera catalog on APIs.io includes 1 Spectral governance ruleset.


  Aiera''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
plans:
- name: Aiera Plans Pricing
  plan_count: 0
  slug: aiera-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Aiera Rate Limits
  slug: aiera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Aiera API Rules
  rule_count: 53
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 18
  slug: aiera-rules
scopes:
- name: Aiera Scopes
  scope_count: 3
  slug: aiera-scopes
  summary_line: 3 scopes · authorization_code
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.63
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 57.8
    developer_ergonomics: 58.7
    discoverability: 80.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    conformance: derived
    contracts:
      callable: 61.9
      derived: 0
      marker_coverage: 52.4
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aiera/aiera-2026-10-11T093253.png
security:
- kind: authentication
  name: Aiera Authentication
  slug: aiera-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Aiera Domain Security
  slug: aiera-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: aiera-earnings-call-research
  slug: aiera-earnings-call-research
  url: https://artifacts.apis.io/aiera/skills/aiera-earnings-call-research.md
- name: aiera-event-calendar-monitoring
  slug: aiera-event-calendar-monitoring
  url: https://artifacts.apis.io/aiera/skills/aiera-event-calendar-monitoring.md
- name: aiera-mcp-agent-access
  slug: aiera-mcp-agent-access
  url: https://artifacts.apis.io/aiera/skills/aiera-mcp-agent-access.md
- name: aiera-sec-filings-and-documents
  slug: aiera-sec-filings-and-documents
  url: https://artifacts.apis.io/aiera/skills/aiera-sec-filings-and-documents.md
slug: aiera
tags:
- Financial Research
- Earnings Calls
- Transcripts
- SEC Filings
- Market Data
- Financial Data
- Broker Research
- Expert Networks
- Speech-to-Text
- Financial Services
- MCP
- Agent-Native
website: https://aiera.com/
---
