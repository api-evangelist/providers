---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/workonmainstreet-com/mcp/workonmainstreet-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workonmainstreet-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/workonmainstreet-com/hosts/workonmainstreet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workonmainstreet-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/workonmainstreet-com/security/workonmainstreet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workonmainstreet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workonmainstreet.com/
- group: company
  title: ''
  type: Blog
  url: https://mainstreet.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainstreet.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mainstreet.com/terms-of-service
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.mainstreet.com/
coverage:
  checked: '2026-10-29'
  detail: The provider's main site returns a JavaScript shell and the developer portal is a SPA, preventing machine-readable API discovery.
  evidence:
  - status: 200
    url: https://workonmainstreet.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: MainStreet is a private holding company that invests in durable businesses across key sectors such as software, AI, infrastructure, sports and entertainment, and finance. It acquires companies, provides operational support, and holds them for the long term, focusing on sustainable growth and reinvestment of profits. The firm emphasizes transparent offers, quick acquisition processes, and maintaining founder involvement, aiming to build lasting value for its portfolio companies.
image: https://mainstreet.com/opengraph.png
layout: provider
mcp_servers:
- description: Remote MCP server at dashboard.mainstreet.com.
  name: MainStreet MCP Server
  slug: workonmainstreet-com-mcp-yml
modified: '2026-10-29'
name: MainStreet
nav: Providers
network: true
overview: 'MainStreet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Holding Company, Investment, Private Equity, Portfolio, and Technology.


  MainStreet''s developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: MainStreet Plans Pricing
  plan_count: 0
  slug: workonmainstreet-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: MainStreet Rate Limits
  slug: workonmainstreet-com-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/workonmainstreet-com/workonmainstreet-com-2026-11-03T150249.png
security:
- kind: authentication
  name: MainStreet Authentication
  slug: workonmainstreet-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: MainStreet Domain Security
  slug: workonmainstreet-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: workonmainstreet-com
tags:
- Holding Company
- Investment
- Private Equity
- Portfolio
- Technology
website: https://workonmainstreet.com/
---
