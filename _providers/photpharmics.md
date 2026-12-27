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
  href: https://artifacts.apis.io/photpharmics/hosts/photpharmics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/photpharmics-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photopharmics.com/aboutus/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photopharmics.com/aboutus/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://photopharmics.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://photopharmics.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://photopharmics.com/category/blog/
- group: auth
  href: https://artifacts.apis.io/photpharmics/security/photpharmics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photpharmics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photopharmics.com
coverage:
  detail: No public API contracts or documentation were found after probing api.photopharmics.com endpoints.
  evidence:
  - status: 0
    url: https://api.photopharmics.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: PhotoPharmics, Inc. develops the investigational photo‑neuromodulation device Celeste® to study and potentially treat Parkinson’s disease. The company focuses on light‑based, non‑invasive interventions that target retinal and circadian signaling pathways, aiming to address motor and non‑motor symptoms for patients living with Parkinson’s. Clinical research is conducted in home‑based settings and the device is not yet authorized for marketing.
layout: provider
modified: '2026-12-18'
name: Photpharmics
nav: Providers
network: true
overview: 'Photpharmics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include photo‑neuromodulation, Medical Devices, and Parkinson''s Disease.


  Photpharmics'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 7.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Photpharmics Domain Security
  slug: photpharmics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: photpharmics
tags:
- photo‑neuromodulation
- Medical Devices
- Parkinson's Disease
website: https://photopharmics.com
---
