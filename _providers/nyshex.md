---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NYFI API provides rate and futures data, market intelligence, benchmarking, and other supply chain data.
  name: NYFI API
  slug: nyfi-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nyshex/plans/nyshex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyshex-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nyshex/hosts/nyshex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyshex-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyshex/vendors/nyshex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nyshex-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://nyshex.com/sign-up?hsLang=en
- group: other
  title: ''
  type: Leadership
  url: https://nyshex.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NYSHEX
- group: auth
  href: https://artifacts.apis.io/nyshex/security/nyshex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyshex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyshex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nyshex.com/nyfi-api?hsLang=en
- group: company
  title: ''
  type: Blog
  url: https://nyshex.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nyshex.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nyshex.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nyshex.com/privacy-policy
coverage:
  checked: '2026-12-17'
  detail: The NYFI API documentation page provides information but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is publicly available.
  evidence:
  - status: 200
    url: https://nyshex.com/nyfi-api?hsLang=en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: NYSHEX provides supply chain software and SCM tools for shipment management, ocean freight index visibility, and risk management. The platform offers market intelligence, rate benchmarking, and index‑linked contracts to help shippers, carriers, NVOCCs, data providers, and financial traders mitigate volatility and make data‑driven decisions.
layout: provider
modified: '2026-12-17'
name: NYSHEX
nav: Providers
network: true
overview: 'NYSHEX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain Software, Ocean Freight, Market Intelligence, Rate Intelligence, and Freight Indices.


  NYSHEX''s developer surface includes signup flow, documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: NYSHEX Plans Pricing
  plan_count: 2
  slug: nyshex-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 20.4
      score: 9.9
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NYSHEX Domain Security
  slug: nyshex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nyshex
tags:
- Supply Chain Software
- Ocean Freight
- Market Intelligence
- Rate Intelligence
- Freight Indices
- Risk Management
- Shippers
- Carrier
website: https://nyshex.com/
---
