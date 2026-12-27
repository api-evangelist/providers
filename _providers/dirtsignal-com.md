---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public records intelligence for real estate acquisition. Code violations, active lien signals, judgments, and lis pendens across Florida counties.
  name: DirtSignal API
  slug: dirtsignal-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dirtsignal-com/plans/dirtsignal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dirtsignal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dirtsignal-com/conformance/dirtsignal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dirtsignal-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/dirtsignal-com/mcp/dirtsignal-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dirtsignal-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dirtsignal-com/mcp/dirtsignal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dirtsignal-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dirtsignal-com/well-known/dirtsignal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dirtsignal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dirtsignal-com/hosts/dirtsignal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dirtsignal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dirtsignal-com/vendors/dirtsignal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dirtsignal-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://dirtsignal.com/status
- group: start
  title: ''
  type: Login
  url: https://dirtsignal.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://dirtsignal.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://dirtsignal.com/api/docs
- group: auth
  href: https://artifacts.apis.io/dirtsignal-com/security/dirtsignal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dirtsignal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dirtsignal.com/
- group: docs
  title: ''
  type: Docs
  url: https://dirtsignal.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://dirtsignal.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dirtsignal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dirtsignal.com/privacy
- group: company
  title: ''
  type: About
  url: https://dirtsignal.com/about
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dirtsignal.com/mcp
  - status: 200
    url: https://dirtsignal.com/
  reason: partner-login
  state: gated
created: '2026-11-05'
description: DirtSignal supplies weekly ranked leads of property distress sourced from public‑record filings such as code cases, lien filings, demolition orders, unsafe‑structure determinations, and tax delinquency. The leads include address, owner, status, jurisdiction, parcel match, and a link to the official record, and are delivered via email, dashboard, CSV export, API, or MCP connector. The service is aimed at acquisition teams, investors, and title companies that need actionable property‑risk data.
image: https://snapog.com/s/https%3A%2F%2Fdirtsignal.com%2F
layout: provider
mcp_servers:
- description: Remote MCP server at dirtsignal.com.
  name: DirtSignal MCP Server
  slug: dirtsignal-com-mcp-yml
modified: '2026-11-05'
name: DirtSignal
nav: Providers
network: true
overview: 'DirtSignal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate Leads, Property Distress, Public Records Data, CSV Export, and Dashboards.


  DirtSignal''s developer surface includes getting-started guide, API reference, pricing, and 15 more developer resources.'
plans:
- name: DirtSignal Plans Pricing
  plan_count: 3
  slug: dirtsignal-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DirtSignal Domain Security
  slug: dirtsignal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dirtsignal-com
tags:
- Real Estate Leads
- Property Distress
- Public Records Data
- CSV Export
- Dashboards
- Investor
- Title Companies
website: https://dirtsignal.com/
---
