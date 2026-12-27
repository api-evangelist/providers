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
  href: https://artifacts.apis.io/transversemedical/hosts/transversemedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transversemedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/transversemedical/vendors/transversemedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transversemedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transversemedical/security/transversemedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transversemedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transversemedical.com/
created: '2026-12-23'
description: TransVerse Medical Inc. (Transverse Medical) is a medical device company developing POINT-GUARD PRO, a catheter-delivered cerebral embolic protection system designed to shield the brain's arch vessels from embolic debris during cardiovascular procedures such as transcatheter aortic valve replacement (TAVR). The device is in clinical evaluation, including a first-in-human patient series and the GUARDIAN feasibility study, and is not yet FDA approved. Its website (transversemedical.com) is currently a launching-soon page; no public API, developer portal or documentation is published.
image: https://transversemedical.com/transverse-medical-logo.png
layout: provider
modified: '2026-12-25'
name: Transverse Medical
nav: Providers
network: true
overview: Transverse Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Cardiovascular, Cerebral Embolic Protection, and TAVR.
random_paper: 20
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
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
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transverse Medical Domain Security
  slug: transversemedical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transversemedical
tags:
- Company
- Medical Devices
- Cardiovascular
- Cerebral Embolic Protection
- TAVR
- Healthcare
website: https://transversemedical.com/
---
