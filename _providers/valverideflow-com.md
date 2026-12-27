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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyed, stateless access to the ValveRide Flow diesel fuel-optimization engine. Send a truck profile, current position, destination, and your discount schedule; Flow routes the leg, discovers truck sto
  name: ValveRide Flow Engine API
  slug: valveride-flow-engine-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/valverideflow-com/mcp/valverideflow-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/valverideflow-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valverideflow-com/well-known/valverideflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valverideflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/valverideflow-com/hosts/valverideflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/valverideflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/valverideflow-com/vendors/valverideflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/valverideflow-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/valverideflow-com/security/valverideflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valverideflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valverideflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://valverideflow.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://valverideflow.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://valverideflow.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://valverideflow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://valverideflow.com/privacy
created: '2026-11-27'
description: ValveRide Flow provides a fuel decision layer for trucking fleets, optimizing diesel purchases through real‑time price data, tax‑aware routing, and contract enforcement. The platform integrates with ELDs, fuel cards, and telematics to recommend the lowest‑cost fueling stops, detect anomalies like fuel theft, and offer dashboards for fleet managers to monitor savings and compliance. By combining live diesel price feeds with fleet contracts, ValveRide Flow helps fleets reduce fuel spend by up to $0.90 per gallon, delivering actionable insights and automated alerts across enterprise and owner‑operator fleets.
image: https://valverideflow.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.valverideflow.com requiring OAuth.
  name: ValveRide Flow MCP Server
  slug: valverideflow-com-mcp-yml
modified: '2026-11-27'
name: ValveRide Flow
nav: Providers
network: true
overview: 'ValveRide Flow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fuel Optimization, Trucking, Fleet Management, Telemetry, and Diesel Pricing.


  ValveRide Flow''s developer surface includes documentation, API reference, pricing, and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ValveRide Flow Domain Security
  slug: valverideflow-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: valverideflow-com
tags:
- Fuel Optimization
- Trucking
- Fleet Management
- Telemetry
- Diesel Pricing
website: https://valverideflow.com/
---
