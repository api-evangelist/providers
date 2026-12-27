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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/minerva-surgical/well-known/minerva-surgical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minerva-surgical-well-known.yml
- group: other
  href: https://artifacts.apis.io/minerva-surgical/hosts/minerva-surgical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minerva-surgical-hosts.yml
- group: other
  href: https://artifacts.apis.io/minerva-surgical/vendors/minerva-surgical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minerva-surgical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/minerva-surgical/security/minerva-surgical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minerva-surgical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minervasurgical.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minervasurgical.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://minervasurgical.com/request-support/
- group: other
  href: https://artifacts.apis.io/minerva-surgical/privacy/minerva-surgical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minerva-surgical-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://minervasurgical.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Minerva Surgical develops minimally invasive devices to treat the root causes of abnormal uterine bleeding (AUB). The company provides innovative, patient‑centric solutions for women’s uterine health, focusing on safe, effective, and minimally invasive treatments.
image: https://minervasurgical.com/wp-content/uploads/2023/02/MinervaSurgical.com-featured-Images-1024x1024.png
layout: provider
modified: '2026-10-22'
name: Minerva Surgical
nav: Providers
network: true
overview: 'Minerva Surgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Women''s Health, Minimally Invasive, and Uterine Bleeding.


  Minerva Surgical''s developer surface includes support and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/minerva-surgical/minerva-surgical-2026-11-03T135629.png
security:
- kind: domain-security
  name: Minerva Surgical Domain Security
  slug: minerva-surgical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: minerva-surgical
tags:
- Company
- Medical Devices
- Women's Health
- Minimally Invasive
- Uterine Bleeding
website: https://minervasurgical.com
---
