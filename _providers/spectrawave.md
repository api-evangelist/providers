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
  href: https://artifacts.apis.io/spectrawave/hosts/spectrawave-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spectrawave-hosts.yml
- group: other
  href: https://artifacts.apis.io/spectrawave/vendors/spectrawave-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spectrawave-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.spectrawave.com/news/
- group: auth
  href: https://artifacts.apis.io/spectrawave/security/spectrawave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectrawave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spectrawave.com
coverage:
  checked: '2026-12-22'
  detail: Attempts to fetch OpenAPI spec at api.spectrawave.com returned no content or HTTP status.
  evidence:
  - status: 0
    url: https://api.spectrawave.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Spectrawave, Inc. is a medical imaging technology company focused on coronary care. It develops advanced optical and computational imaging systems, such as the HyperVue Imaging System and X1-FFR catheter, to provide deep OCT and NIRS imaging combined with wire‑free physiology assessment. The company aims to improve diagnosis and treatment decisions for patients with coronary artery disease, offering AI‑enhanced analysis for rapid, precise percutaneous coronary interventions. SpectraWAVE is headquartered in Bedford, Massachusetts and serves clinicians worldwide.
image: https://www.spectrawave.com/wp-content/uploads/2025/10/console-for-header-scaled.png
layout: provider
modified: '2026-12-22'
name: Spectrawave
nav: Providers
network: true
overview: Spectrawave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging, Coronary Care, Optical Imaging, Artificial Intelligence, and Health Tech.
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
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
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spectrawave Domain Security
  slug: spectrawave-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spectrawave
tags:
- Medical Imaging
- Coronary Care
- Optical Imaging
- Artificial Intelligence
- Health Tech
website: https://www.spectrawave.com
---
