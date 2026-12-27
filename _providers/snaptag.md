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
- group: other
  href: https://artifacts.apis.io/snaptag/hosts/snaptag-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snaptag-hosts.yml
- group: other
  href: https://artifacts.apis.io/snaptag/vendors/snaptag-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snaptag-vendors.yml
- group: auth
  href: https://artifacts.apis.io/snaptag/security/snaptag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snaptag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snaptag.com
- group: docs
  title: ''
  type: Documentation
  url: https://snaptag.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snaptag.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snaptag.com/terms
- group: operate
  title: ''
  type: Support
  url: https://snaptag.com/support
coverage:
  checked: '2026-12-22'
  detail: The site provides product information but no developer program or API documentation was found.
  evidence:
  - status: 200
    url: https://snaptag.com/about
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Snaptag provides wireless IoT tags that assign each asset, container, or shipment a unique digital identity and capture location, temperature, and indoor‑zone data. The tags communicate via fixed indoor gateways or cellular gateways for in‑transit monitoring. The system is marketed to logistics, warehousing, supply‑chain, healthcare, cold‑chain, and manufacturing operations that need asset visibility and condition monitoring.
image: https://snaptag.com/assets/HXweAjkuEOI_YAWkH19K1G3gG0AX_0WNryEuBoOvqTTsn3Unms-V542YHHEpdIr9UmQcef8_rCSiKUxivZBt6SAUjBdNsCdEbtng_wz0EudYP6fJ3tXd68tUxhdsAcnE4Iy9agBLotlkMTAnMIw5UjR97X2kQkiqtv4nXrpGONzDsRL2Q3TTEYkarA5iiX1D-DYvkMhCy.jpeg
layout: provider
modified: '2026-12-22'
name: Snaptag
nav: Providers
network: true
overview: 'Snaptag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Tracking, Temperature Monitoring, Indoor Zone Tracking, IoT Sensors, and Supply Chain.


  Snaptag''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snaptag Domain Security
  slug: snaptag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snaptag
tags:
- Asset Tracking
- Temperature Monitoring
- Indoor Zone Tracking
- IoT Sensors
- Supply Chain
- Logistics
- Healthcare
- Manufacturing
website: https://snaptag.com
---
