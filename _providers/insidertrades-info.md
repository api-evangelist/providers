---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/insidertrades-info/mcp/insidertrades-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insidertrades-info-mcp.yml
- group: other
  href: https://artifacts.apis.io/insidertrades-info/hosts/insidertrades-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insidertrades-info-hosts.yml
- group: auth
  href: https://artifacts.apis.io/insidertrades-info/security/insidertrades-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insidertrades-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insidertrades.info/
- group: docs
  title: ''
  type: Documentation
  url: https://insidertrades.info/overview
- group: docs
  title: ''
  type: APIReference
  url: https://insidertrades.info/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://insidertrades.info/overview
- group: operate
  title: ''
  type: Support
  url: https://insidertrades.info/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insidertrades.info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insidertrades.info/dataprotection
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine‑readable contract was found; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://www.insidertrades.info/api
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: Insidertrades.info provides a free service that tracks insider trading activity across public companies. Users can subscribe to newsletters to receive alerts when insiders buy or sell shares, view detailed transaction data, and explore market trends. The platform aims to increase market transparency by aggregating insider filings and presenting them in an accessible format.
image: https://insidertrades.info/insidertrades_fb-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.insidertrades.info.
  name: Insidertrades.info MCP Server
  slug: insidertrades-info-mcp-yml
modified: '2026-11-12'
name: Insidertrades.info
nav: Providers
network: true
overview: 'Insidertrades.info is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Insider Trading, Alerts, Data, and Transparency.


  Insidertrades.info''s developer surface includes documentation, API reference, getting-started guide, support, and 6 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insidertrades-info/insidertrades-info-2026-12-08T220719.png
security:
- kind: domain-security
  name: Insidertrades.info Domain Security
  slug: insidertrades-info-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insidertrades-info
tags:
- Finance
- Insider Trading
- Alerts
- Data
- Transparency
- Company
website: https://insidertrades.info/
---
