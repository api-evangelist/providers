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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/evoly/hosts/evoly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evoly-hosts.yml
- group: other
  href: https://artifacts.apis.io/evoly/vendors/evoly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evoly-vendors.yml
- group: build
  href: https://artifacts.apis.io/evoly/packages/evoly-packages.yml
  title: ''
  type: SDKs
  url: packages/evoly-packages.yml
- group: build
  href: https://artifacts.apis.io/evoly/packages/evoly-packages.yml
  title: ''
  type: Packages
  url: packages/evoly-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evolyenergy
- group: auth
  href: https://artifacts.apis.io/evoly/security/evoly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evoly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evolyenergy.com
- group: company
  title: ''
  type: Blog
  url: https://www.evolyenergy.com/en/blog
- group: start
  title: ''
  type: Login
  url: https://metering.evolyenergy.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evolyenergy
created: '2026-12-15'
description: Evoly (Y Combinator S22, founded 2021) makes LoRa-based smart metering transceivers and subscription software that let utilities and municipalities read water, gas, heat and electricity meters remotely, detect leaks and network anomalies, manage users, and automate pricing and invoicing with no upfront hardware cost. It also offers IoT sensors for smart waste management that report bin fill levels to optimize collection routes. Its customer platform runs at metering.evolyenergy.com.
image: https://www.evolyenergy.com/favicon.ico
layout: provider
modified: '2026-12-16'
name: Evoly
nav: Providers
network: true
overview: 'Evoly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Metering, Utilities, IoT, and LoRA.


  Evoly''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Evoly Plans Pricing
  plan_count: 0
  slug: evoly-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Evoly Rate Limits
  slug: evoly-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evoly Domain Security
  slug: evoly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evoly
tags:
- Company
- Smart Metering
- Utilities
- IoT
- LoRA
- Energy
- Water
- Waste Management
- Climate
website: https://www.evolyenergy.com
---
