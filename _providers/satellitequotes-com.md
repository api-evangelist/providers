---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable MCP contract providing tool list and endpoint for SatelliteQuotes API.
  name: SatelliteQuotes MCP
  slug: satellitequotes-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/satellitequotes-com/plans/satellitequotes-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/satellitequotes-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/satellitequotes-com/mcp/satellitequotes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/satellitequotes-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/satellitequotes-com/hosts/satellitequotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satellitequotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/satellitequotes-com/vendors/satellitequotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/satellitequotes-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.satellitequotes.com/login
- group: auth
  href: https://artifacts.apis.io/satellitequotes-com/security/satellitequotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satellitequotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.satellitequotes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.satellitequotes.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.satellitequotes.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.satellitequotes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.satellitequotes.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.satellitequotes.com/blog
created: '2026-11-23'
description: SatelliteQuotes provides a SaaS platform that uses satellite imagery and AI to generate instant roofing and exterior service quotes for contractors. By embedding a widget on contractor websites, homeowners receive price estimates within seconds after entering their address. The service offers unlimited leads, no per‑lead fees, and customizable branding, with pricing plans starting at $49.99 per month. It aims to replace traditional lead‑generation ads with automated, data‑driven quoting.
image: https://www.satellitequotes.com/og?title=SatelliteQuotes
layout: provider
mcp_servers:
- description: Remote MCP server at www.satellitequotes.com.
  name: SatelliteQuotes MCP Server
  slug: satellitequotes-com-mcp-yml
modified: '2026-11-23'
name: SatelliteQuotes
nav: Providers
network: true
overview: 'SatelliteQuotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Roofing, Artificial Intelligence, Lead Generation, and Satellite Imagery.


  SatelliteQuotes'' developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: SatelliteQuotes Plans Pricing
  plan_count: 2
  slug: satellitequotes-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SatelliteQuotes Domain Security
  slug: satellitequotes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: satellitequotes-com
tags:
- Software-as-a-Service
- Roofing
- Artificial Intelligence
- Lead Generation
- Satellite Imagery
- Contractor Tools
website: https://www.satellitequotes.com/
---
