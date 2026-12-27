---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP API that backs the Nira Energy Prospecting Tool and In-Queue Tool — the interconnection-capacity and ISO-aligned power-flow analytics surface that developers, utilities, and transmission planners
  name: Nira Energy API
  slug: nira-energy-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/nira-energy/hosts/nira-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nira-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/nira-energy/vendors/nira-energy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nira-energy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nira-energy/security/nira-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nira-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.niraenergy.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.niraenergy.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.niraenergy.com/team
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.niraenergy.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.niraenergy.com/
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/niraenergy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.niraenergy.com/
coverage:
  checked: '2026-12-24'
  detail: Nira Energy publishes a developer-facing API at api.niraenergy.com and a dedicated docs host at docs.niraenergy.com (React SPA whose meta description reads "Developers use Nira to find POIs with available capacity."), but every documentation path 307s to app.niraenergy.com/docs-authentication (customer login) and every unauthenticated request to api.niraenergy.com answers HTTP 400 with "Missing Authorization or Cookie header in JWT authentication mode". No public OpenAPI/AsyncAPI/GraphQL/gRPC/WSDL contract is served — probes of /openapi.json, /openapi.yaml, /swagger.json, /api-docs, /graphql, /redoc, /schema and /.well-known/oauth-* on api.niraenergy.com each returned the same JWT-gate 400.
  evidence:
  - status: 200
    url: https://docs.niraenergy.com/prospecting-common-docs/
  - status: 400
    url: https://api.niraenergy.com/
  - status: 400
    url: https://api.niraenergy.com/openapi.json
  - status: 400
    url: https://api.niraenergy.com/graphql
  - status: 403
    url: https://api.niraenergy.com/mcp
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Nira Energy delivers transparent, ISO-aligned capacity and cost data that helps generation developers, large load (including data center) customers, utilities, and transmission planners de-risk interconnection, avoid false-positive forecasts, and accelerate clean-energy projects. Its platform replicates ERIS and NRIS study methodologies (rather than FCITC approximations) through a Prospecting Tool and an In-Queue Tool, used by 100+ developers across 700+ GW of modeled projects.
image: https://framerusercontent.com/images/xclk5eAYrHu4bOAdKfitcN3vZI.png
layout: provider
modified: '2026-12-24'
name: Nira Energy
nav: Providers
network: true
overview: 'Nira Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Grid, and Transmission.


  Nira Energy''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Nira Energy Plans Pricing
  plan_count: 0
  slug: nira-energy-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Nira Energy Rate Limits
  slug: nira-energy-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.7
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nira Energy Domain Security
  slug: nira-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nira-energy
tags:
- Company
- Energy
- Electricity
- Grid
- Transmission
- Interconnection
- Clean Energy
- Climate Tech
website: https://www.niraenergy.com/
---
