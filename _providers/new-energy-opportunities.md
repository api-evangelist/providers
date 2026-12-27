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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API information not publicly documented; no machine‑readable contract discovered.
  name: New Energy Opportunities API
  slug: new-energy-opportunities-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/new-energy-opportunities/well-known/new-energy-opportunities-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/new-energy-opportunities-well-known.yml
- group: other
  href: https://artifacts.apis.io/new-energy-opportunities/hosts/new-energy-opportunities-hosts.yml
  title: ''
  type: Hosts
  url: hosts/new-energy-opportunities-hosts.yml
- group: other
  href: https://artifacts.apis.io/new-energy-opportunities/vendors/new-energy-opportunities-vendors.yml
  title: ''
  type: Vendors
  url: vendors/new-energy-opportunities-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://newenergyopportunities.com/register-your-investment-interest/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newenergyopportunities.com/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://newenergyopportunities.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://newenergyopportunities.com/team/mark-bouris/
- group: auth
  href: https://artifacts.apis.io/new-energy-opportunities/security/new-energy-opportunities-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-energy-opportunities-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newenergyopportunities.com/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite probing known API hosts.
  evidence:
  - status: unreachable
    url: https://api.newenergyopportunities.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: New Energy Opportunities (NEO) is the world’s largest and most diversified clean energy holding company, investing in 15+ groundbreaking companies and projects across North America, Europe, Asia and Australia. It offers pre‑IPO investment opportunities and aims to build a portfolio delivering clean power and transport for the next century, focusing on economically viable, long‑term clean energy solutions.
image: https://newenergyopportunities.com/wp-content/uploads/2023/02/Social-Preview.jpg
layout: provider
modified: '2026-12-16'
name: New Energy Opportunities
nav: Providers
network: true
overview: 'New Energy Opportunities is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clean Energy, Investment, Renewables, Holding Company, and Cleantech.


  New Energy Opportunities'' developer surface includes signup flow and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 13.2
      score: 10.2
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New Energy Opportunities Domain Security
  slug: new-energy-opportunities-domain-security
  summary_line: TLSv1.3 · DMARC
slug: new-energy-opportunities
tags:
- Clean Energy
- Investment
- Renewables
- Holding Company
- Cleantech
website: https://newenergyopportunities.com/
---
