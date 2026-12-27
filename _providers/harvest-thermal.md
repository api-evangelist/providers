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
- group: operate
  title: ''
  type: Support
  url: https://www.harvest-thermal.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.harvest-thermal.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harvest-thermal.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.harvest-thermal.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.harvest-thermal.com/open/installer/installation-manual/thermostat-setup/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harvest-thermal.com/
- group: other
  href: https://artifacts.apis.io/harvest-thermal/hosts/harvest-thermal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/harvest-thermal-hosts.yml
- group: other
  href: https://artifacts.apis.io/harvest-thermal/vendors/harvest-thermal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/harvest-thermal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/harvest-thermal/security/harvest-thermal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvest-thermal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.harvest-thermal.com
coverage:
  checked: '2026-12-18'
  detail: OpenAPI spec endpoints return 403 Forbidden, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.harvest-thermal.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-03'
description: Harvest Thermal provides a smart thermal battery HVAC system that combines a high‑efficiency air‑to‑water heat pump with water‑tank thermal storage. The system supplies heating, hot water and air‑conditioning for homes and multifamily buildings, aiming to reduce utility bills and emissions. It integrates forecasting and learning software to optimize energy use and can qualify for various incentives.
layout: provider
modified: '2026-12-03'
name: Harvest Thermal
nav: Providers
network: true
overview: 'Harvest Thermal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include HVAC, Heat Pumps, Thermal Storage, Residential Energy, and Multifamily.


  Harvest Thermal''s developer surface includes support, signup flow, getting-started guide, documentation, and 6 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harvest-thermal/harvest-thermal-2026-12-08T213944.png
security:
- kind: domain-security
  name: Harvest Thermal Domain Security
  slug: harvest-thermal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harvest-thermal
tags:
- HVAC
- Heat Pumps
- Thermal Storage
- Residential Energy
- Multifamily
- Energy Efficiency
website: https://www.harvest-thermal.com
---
