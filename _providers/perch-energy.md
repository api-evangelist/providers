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
  href: https://artifacts.apis.io/perch-energy/well-known/perch-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perch-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/perch-energy/hosts/perch-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perch-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/perch-energy/vendors/perch-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perch-energy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perchenergy.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perchenergy.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.perchenergy.com/press/b-corp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.perchenergy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.perchenergy.com/blog/energy/led-vs-cfl
- group: auth
  href: https://artifacts.apis.io/perch-energy/security/perch-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perch-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perchenergy.com
coverage:
  checked: '2026-12-17'
  detail: Provider's openapi.yaml points to Arcadia API and does not belong to Perch Energy; no owned spec found.
  evidence:
  - status: 200
    url: https://api.perchenergy.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Perch Energy is a community solar platform that enables renters, homeowners, and businesses to subscribe to local solar farms without installing panels on their own property. By matching customers with nearby solar projects, Perch helps lower electricity bills while supporting clean, renewable energy generation. The service offers flexible subscription plans, transparent pricing, and a user-friendly dashboard to track energy savings and environmental impact.
image: https://images.prismic.io/perch-energy/aQxzEbpReVYa4Hxs_hero-solar-farm.jpg?auto=format,compress&rect=116,0,1208,634&w=2400&h=1260
layout: provider
modified: '2026-12-17'
name: Perch Energy
nav: Providers
network: true
overview: 'Perch Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Renewable Energy, Community Solar, and Energy Savings.


  Perch Energy''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perch Energy Domain Security
  slug: perch-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perch-energy
tags:
- Company
- Solar
- Renewable Energy
- Community Solar
- Energy Savings
- Subscription
website: https://www.perchenergy.com
---
