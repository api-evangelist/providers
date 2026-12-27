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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/salviabioelectronics/hosts/salviabioelectronics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salviabioelectronics-hosts.yml
- group: other
  href: https://artifacts.apis.io/salviabioelectronics/vendors/salviabioelectronics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salviabioelectronics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salviabioelectronics.com/article/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.salviabioelectronics.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.salviabioelectronics.com/team
- group: auth
  href: https://artifacts.apis.io/salviabioelectronics/security/salviabioelectronics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salviabioelectronics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.salviabioelectronics.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.salviabioelectronics.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Salvia BioElectronics is a clinical‑stage medical device company founded in 2017, developing an investigational neuromodulation therapy (MySalvia) for patients with resistant migraine and cluster headache. The company combines expertise in medical devices, clinical development and entrepreneurship to create ultra‑thin implants and a wearable controller that deliver gentle electrical pulses to target nerves, aiming to reduce migraine frequency and severity. Salvia’s technology is currently evaluated in clinical studies across Europe, Australia and the United States.
image: https://cdn.prod.website-files.com/68809eb754fe33d63d2a3c5f/68809eb754fe33d63d2a3db7_MySalvia%20Device%204.jpg
layout: provider
modified: '2026-12-20'
name: Salvia BioElectronics
nav: Providers
network: true
overview: Salvia BioElectronics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neuromodulation, Migraine, and Clinical Stage.
random_paper: 13
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Salvia BioElectronics Domain Security
  slug: salviabioelectronics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salviabioelectronics
tags:
- Company
- Medical Devices
- Neuromodulation
- Migraine
- Clinical Stage
website: https://www.salviabioelectronics.com
---
