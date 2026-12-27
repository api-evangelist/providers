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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/harvest-power/llms/harvest-power-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harvest-power-llms.txt
- group: other
  href: https://artifacts.apis.io/harvest-power/hosts/harvest-power-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harvest-power-hosts.yml
- group: other
  href: https://artifacts.apis.io/harvest-power/vendors/harvest-power-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harvest-power-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harvestpowersolar.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harvestpowersolar.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/harvest-power/security/harvest-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvest-power-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harvestpowersolar.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's website or API hosts.
  evidence:
  - status: 200
    url: https://harvestpowersolar.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Harvest Power LLC provides residential and commercial solar panel installations, battery storage solutions, and energy management services across New York, New Jersey, and Connecticut. With over 5,000 customers and more than 15 years of experience, the company offers subscription lease packages, purchase options, and comprehensive support including EV charging and roofing solutions. Their focus is on delivering high‑quality, reliable renewable energy systems tailored to each client’s needs, backed by strong customer satisfaction and BBB A+ rating.
image: https://harvestpowersolar.com/assets/images/social/harvest-power-homepage-1200x630.jpg
layout: provider
modified: '2026-12-03'
name: Harvest Power
nav: Providers
network: true
overview: Harvest Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Energy, Renewables, Installations, and Battery.
random_paper: 7
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harvest-power/harvest-power-2026-12-08T213938.png
security:
- kind: domain-security
  name: Harvest Power Domain Security
  slug: harvest-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harvest-power
tags:
- Solar
- Energy
- Renewables
- Installations
- Battery
website: https://harvestpowersolar.com/
---
