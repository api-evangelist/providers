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
api_count: 1
apis:
- description: API for Stradoslabs platform providing respiratory endpoint data
  name: Stradoslabs API
  slug: stradoslabs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/stradoslabs/well-known/stradoslabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stradoslabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/stradoslabs/hosts/stradoslabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stradoslabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/stradoslabs/vendors/stradoslabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stradoslabs-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stradoslabs.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://stradoslabs.com/about/news/
- group: other
  title: ''
  type: Leadership
  url: https://stradoslabs.com/about/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.stradoslabs.com/
- group: auth
  href: https://artifacts.apis.io/stradoslabs/security/stradoslabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stradoslabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stradoslabs.com
coverage:
  checked: '2026-12-22'
  detail: Developer portal returns 403 for /docs and OpenAPI URLs require authentication.
  evidence:
  - status: 403
    url: https://dev.stradoslabs.com/docs
  - status: 403
    url: https://api.stradoslabs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Strados Labs provides integrated respiratory endpoint solutions for clinical trials, offering FDA‑cleared devices and AI‑driven analytics across spirometry, cough monitoring, lung sound analysis, FeNO and eCOA. Founded by clinicians and patients, the company combines wearable biosensors, machine learning, and expert review to deliver regulatory‑grade data worldwide.
layout: provider
modified: '2026-12-22'
name: Stradoslabs
nav: Providers
network: true
overview: 'Stradoslabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Respiratory Monitoring, Clinical Trials, Spirometry, Cough Monitoring, and FeNO.


  Stradoslabs'' developer surface includes documentation and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stradoslabs Domain Security
  slug: stradoslabs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stradoslabs
tags:
- Respiratory Monitoring
- Clinical Trials
- Spirometry
- Cough Monitoring
- FeNO
- eCOA
- Medical Devices
website: https://stradoslabs.com
---
