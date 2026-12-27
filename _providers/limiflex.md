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
  href: https://artifacts.apis.io/limiflex/hosts/limiflex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limiflex-hosts.yml
- group: other
  href: https://artifacts.apis.io/limiflex/vendors/limiflex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limiflex-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.limiflex.com/news
- group: auth
  href: https://artifacts.apis.io/limiflex/security/limiflex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limiflex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.limiflex.com/
coverage:
  checked: '2026-12-06'
  detail: No public API documentation or contract was found for limiflex.
  evidence:
  - status: 0
    url: https://api.limiflex.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: LimiFlex, part of Empirical Spine, Inc., develops the Dynamic Sagittal Tether – an FDA‑approved, minimally invasive device offering an alternative to spinal fusion for patients with grade I lumbar degenerative spondylolisthesis and spinal stenosis. The company provides clinical information, patient labeling, and related publications, aiming to improve outcomes for healthcare professionals treating low‑back conditions.
image: http://static1.squarespace.com/static/610b2d5d5ffeb030ef339f57/t/69d039820f05f5653c788ae8/1775253890810/Empirical+Spine_ICON_CLR.png?format=1500w
layout: provider
modified: '2026-12-05'
name: LimiFlex
nav: Providers
network: true
overview: LimiFlex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Spine Health, FDA-Approved, Minimally Invasive, and Healthcare.
random_paper: 18
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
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
  previous_composite: 3.3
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limiflex/limiflex-2026-12-08T224732.png
security:
- kind: domain-security
  name: LimiFlex Domain Security
  slug: limiflex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: limiflex
tags:
- Medical Devices
- Spine Health
- FDA-Approved
- Minimally Invasive
- Healthcare
website: https://www.limiflex.com/
---
