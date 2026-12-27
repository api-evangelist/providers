---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Qogita's REST API for retailers and integration partners on api.qogita.com, covering catalog, ordering, and fulfilment workflows. Documented via the developer portal (hosted on Notion).
  name: Qogita API
  slug: qogita-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.qogita.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.qogita.com/blog/rss/
- group: company
  title: ''
  type: Website
  url: https://www.qogita.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.qogita.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.qogita.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qogita.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.qogita.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.qogita.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qogita.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qogita.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.qogita.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qogita
- group: agent
  href: https://artifacts.apis.io/qogita/mcp/qogita-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qogita-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qogita/well-known/qogita-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qogita-well-known.yml
- group: auth
  href: https://artifacts.apis.io/qogita/authentication/qogita-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qogita-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qogita/scopes/qogita-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/qogita-scopes.yml
- group: design
  href: https://artifacts.apis.io/qogita/conformance/qogita-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qogita-conformance.yml
- group: design
  href: https://artifacts.apis.io/qogita/lifecycle/qogita-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qogita-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/qogita/llms/qogita-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qogita-llms.txt
- group: auth
  href: https://artifacts.apis.io/qogita/security/qogita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qogita-domain-security.yml
- group: other
  href: https://artifacts.apis.io/qogita/privacy/qogita-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qogita-privacy-policy.yml
created: '2026-07-17'
description: Qogita is Europe's B2B wholesale marketplace for the health and beauty sector, connecting retailers to a combined catalog of more than 500 suppliers and distributors and over 10,000 brands with guaranteed authenticity for EU and UK retail. Qogita handles sourcing, ordering, payment, and logistics across borders, and exposes a REST API at api.qogita.com (documented at developers.qogita.com) alongside a hosted, OAuth-protected Model Context Protocol (MCP) server for agent access. The company is backed by Accel and Bessemer Venture Partners.
image: https://www.qogita.com/
layout: provider
mcp_servers:
- description: Remote MCP server at api.qogita.com over HTTP.
  name: Qogita Staff MCP - Production
  slug: qogita-staff-mcp---production
modified: '2026-10-06'
name: Qogita
nav: Providers
network: true
overview: 'Qogita is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Wholesale, Marketplace, and Health and Beauty.


  Qogita''s developer surface includes engineering blog, documentation, support, authentication, and 17 more developer resources.'
random_paper: 5
scopes:
- name: Qogita Scopes
  scope_count: 1
  slug: qogita-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 20.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 21.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qogita/qogita-2026-09-02T152533.png
security:
- kind: authentication
  name: Qogita Authentication
  slug: qogita-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Qogita Domain Security
  slug: qogita-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qogita
tags:
- Company
- E-Commerce
- Wholesale
- Marketplace
- Health and Beauty
- B2B
- Retail
- Distribution
website: https://www.qogita.com/
---
