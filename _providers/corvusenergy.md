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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/corvusenergy/hosts/corvusenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corvusenergy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corvusenergy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corvusenergy.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://corvusenergy.com/news
- group: other
  title: ''
  type: Leadership
  url: https://corvusenergy.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/corvusenergy/security/corvusenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corvusenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corvusenergy.com
- group: commercial
  href: https://artifacts.apis.io/corvusenergy/terms/corvusenergy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corvusenergy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corvusenergy/privacy/corvusenergy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corvusenergy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/corvusenergy/data-license/corvusenergy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corvusenergy-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: OpenAPI spec not found at https://api.corvusenergy.com/openapi.json (404)
  evidence:
  - status: 404
    url: https://api.corvusenergy.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Corvus Energy, founded in 2009, provides zero‑emission energy storage solutions for the maritime industry. The company designs, manufactures and deploys battery systems that power hybrid and fully electric vessels, aiming to reduce diesel consumption and CO₂ emissions worldwide. With over 1,300 installations and more than 50% market share in maritime zero‑emission solutions, Corvus Energy serves a global customer base across shipping, offshore, and ferry sectors, delivering innovative, reliable and sustainable power.
layout: provider
modified: '2026-10-11'
name: Corvusenergy
nav: Providers
network: true
overview: Corvusenergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Maritime, Battery, Zero Emission, and Cleantech.
random_paper: 4
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corvusenergy/corvusenergy-2026-11-03T125415.png
security:
- kind: domain-security
  name: Corvusenergy Domain Security
  slug: corvusenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corvusenergy
tags:
- Energy
- Maritime
- Battery
- Zero Emission
- Cleantech
- Company
website: https://corvusenergy.com
---
