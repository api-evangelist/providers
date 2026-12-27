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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/artin-energy/well-known/artin-energy-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/artin-energy-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/artin-energy/well-known/artin-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/artin-energy-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/artin-energy/hosts/artin-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artin-energy-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artinenergy.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/artin-energy/security/artin-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/artin-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/artin-energy/security/artin-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artin-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://artinenergy.com
- group: other
  href: https://artifacts.apis.io/artin-energy/privacy/artin-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artin-energy-privacy-policy.yml
coverage:
  checked: '2026-09-26'
  detail: No public API specifications were found for Artin Energy; attempts to fetch OpenAPI files from api.artinenergy.com and artinenergy.com returned errors or HTML pages.
  evidence:
  - status: error
    url: https://api.artinenergy.com/openapi.json
  - status: 404
    url: https://artinenergy.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-09-26'
description: Artin Energy provides solar and renewable energy solutions for businesses, including solar modules, green hydrogen, energy storage, EV charging stations, and hydroponics powered by AI. The company offers engineering, procurement, and construction services, power purchase agreements, and consulting to optimize energy use for commercial clients.
layout: provider
modified: '2026-09-26'
name: Artin Energy
nav: Providers
network: true
overview: Artin Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewables, Solar, Green Hydrogen, and Storage.
random_paper: 37
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 13.2
      score: 13.4
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 9.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artin-energy/artin-energy-2026-10-11T100430.png
security:
- kind: domain-security
  name: Artin Energy Domain Security
  slug: artin-energy-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Artin Energy Vulnerability Disclosure
  slug: artin-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: artin-energy
tags:
- Energy
- Renewables
- Solar
- Green Hydrogen
- Storage
- EV Charging
website: https://artinenergy.com
---
