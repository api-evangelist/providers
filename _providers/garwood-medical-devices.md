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
  href: https://artifacts.apis.io/garwood-medical-devices/hosts/garwood-medical-devices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/garwood-medical-devices-hosts.yml
- group: auth
  href: https://artifacts.apis.io/garwood-medical-devices/security/garwood-medical-devices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garwood-medical-devices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://garwoodmedicaldevices.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://garwoodmedicaldevices.com/about-us/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://garwoodmedicaldevices.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://garwoodmedicaldevices.com/privacy-statement/
coverage:
  checked: '2026-12-02'
  detail: No public API documentation or machine-readable contract was found on the provider's website or API subdomains.
  evidence:
  - status: 0
    url: https://api.garwoodmedicaldevices.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Garwood Medical Devices, LLC is a medical device company focused on innovative solutions to improve patient outcomes. The company develops and markets advanced orthopedic and surgical technologies, including the BioPrax™ platform. Their mission is to change the world one patient at a time, offering cutting‑edge products and staying up to date with the latest medical advancements.
layout: provider
modified: '2026-12-02'
name: Garwood Medical Devices
nav: Providers
network: true
overview: Garwood Medical Devices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Implant Infection Control, and FDA Investigation.
random_paper: 23
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/garwood-medical-devices/garwood-medical-devices-2026-12-08T211422.png
security:
- kind: domain-security
  name: Garwood Medical Devices Domain Security
  slug: garwood-medical-devices-domain-security
  summary_line: TLSv1.3
slug: garwood-medical-devices
tags:
- Medical Devices
- Implant Infection Control
- FDA Investigation
website: https://garwoodmedicaldevices.com/
---
