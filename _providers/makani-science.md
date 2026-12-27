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
  href: https://artifacts.apis.io/makani-science/hosts/makani-science-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makani-science-hosts.yml
- group: other
  href: https://artifacts.apis.io/makani-science/vendors/makani-science-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makani-science-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://makaniscience.net/team/michael-chu/
- group: auth
  href: https://artifacts.apis.io/makani-science/security/makani-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makani-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makaniscience.net/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://makaniscience.net/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Makani Science develops a non‑invasive breathing sensor that continuously monitors pulmonary function, including respiratory rate, tidal volume, and minute ventilation. The device targets clinical and home settings, enabling remote patient monitoring and supporting research on anesthesia care and postoperative hypoxemia. Backed by Y‑Combinator, the company aims to improve health outcomes through wearable sensor technology.
image: https://makaniscience.net/wp-content/uploads/2025/05/Makani_Logo_color-copy.png
layout: provider
modified: '2026-12-21'
name: Makani Science
nav: Providers
network: true
overview: Makani Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Wearables, Sensor, and Remote Monitoring.
random_paper: 0
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Makani Science Domain Security
  slug: makani-science-domain-security
  summary_line: TLSv1.3
slug: makani-science
tags:
- Company
- Health Tech
- Wearables
- Sensor
- Remote Monitoring
website: https://makaniscience.net/
---
