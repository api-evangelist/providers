---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE, scope conferences:read) over the ConferenceGrid conference catalogue. The /mcp page documents nine read-only tools - search_conferenc
  name: ConferenceGrid MCP Server
  slug: conferencegrid-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/conferencegrid-com/rate-limits/conferencegrid-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conferencegrid-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/conferencegrid-com/plans/conferencegrid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conferencegrid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conferencegrid-com/conventions/conferencegrid-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conferencegrid-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/conferencegrid-com/authentication/conferencegrid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conferencegrid-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/conferencegrid-com/scopes/conferencegrid-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/conferencegrid-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/conferencegrid-com/conformance/conferencegrid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conferencegrid-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conferencegrid-com/llms/conferencegrid-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conferencegrid-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/conferencegrid-com/mcp/conferencegrid-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conferencegrid-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/conferencegrid-com/well-known/conferencegrid-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conferencegrid-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/conferencegrid-com/hosts/conferencegrid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conferencegrid-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/conferencegrid-com/integrations/conferencegrid-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/conferencegrid-com-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://conferencegrid.com/for/developers
- group: auth
  href: https://artifacts.apis.io/conferencegrid-com/security/conferencegrid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conferencegrid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conferencegrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://conferencegrid.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://conferencegrid.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://conferencegrid.com/pricing
- group: start
  title: ''
  type: Login
  url: https://conferencegrid.com/login
- group: operate
  title: ''
  type: Support
  url: https://conferencegrid.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conferencegrid.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conferencegrid.com/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://conferencegrid.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/conferencegrid-com/terms/conferencegrid-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conferencegrid-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conferencegrid-com/privacy/conferencegrid-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conferencegrid-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conferencegrid-com/eligibility/conferencegrid-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conferencegrid-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conferencegrid-com/ai-preferences/conferencegrid-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conferencegrid-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conferencegrid-com/data-license/conferencegrid-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conferencegrid-com-data-license.yml
created: '2026-11-04'
description: ConferenceGrid is a conference database and conference-intelligence service for B2B sales, marketing and event teams. It lets you look up any company and see every conference it sponsors, exhibits at or speaks at, across thousands of upcoming conferences, trade shows, expos and summits worldwide. Speakers, sponsors and exhibitors are first-class records in one graph, and tracking features (Slack alerts, call-for-speakers deadlines, company presence across editions) are free during beta. It also publishes a read-only remote MCP server at https://conferencegrid.com/api/mcp so Claude, ChatGPT and other clients can query the catalogue after signing in with OAuth 2.1 and PKCE. No API key is needed.
image: https://conferencegrid.com/opengraph-image?162c1062f9a8a957
layout: provider
mcp_servers:
- description: Official read-only remote MCP server over the ConferenceGrid B2B conference catalogue (events, speakers, sponsors, exhibitors, open calls for speakers). Streamable HTTP, stateless, OAuth 2.1 with PKCE
  name: ConferenceGrid MCP Server
  slug: conferencegrid-mcp-server
modified: '2026-11-04'
name: ConferenceGrid
nav: Providers
network: true
overview: 'ConferenceGrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conferences, Event, Trade Shows, and Sales Intelligence.


  ConferenceGrid''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: ConferenceGrid Plans Pricing
  plan_count: 2
  slug: conferencegrid-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: ConferenceGrid Rate Limits
  slug: conferencegrid-com-rate-limits
scopes:
- name: ConferenceGrid Scopes
  scope_count: 1
  slug: conferencegrid-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 33.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConferenceGrid Authentication
  slug: conferencegrid-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ConferenceGrid Domain Security
  slug: conferencegrid-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conferencegrid-com
tags:
- Company
- Conferences
- Event
- Trade Shows
- Sales Intelligence
- B2B
- Sponsorship
- MCP
website: https://conferencegrid.com/
---
