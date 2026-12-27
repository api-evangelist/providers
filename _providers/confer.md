---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/confer/hosts/confer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/confer-hosts.yml
- group: other
  title: Carbon Black
  type: ParentCompany
  url: https://apis.io/providers/carbon-black/
- group: other
  title: ''
  type: Archive
  url: http://web.archive.org/web/20160329013100/https://www.confer.net/
- group: other
  title: ''
  type: Successor
  url: https://www.broadcom.com/products/carbon-black
coverage:
  checked: '2026-11-25'
  detail: Confer was acquired by Carbon Black in 2016 and confer.net no longer resolves in DNS; the product survives only as Broadcom Carbon Black, profiled separately.
  evidence:
  - status: 0
    url: https://www.confer.net/
  - status: 200
    url: https://www.broadcom.com/products/carbon-black
  reason: defunct
  state: none
created: '2026-07-17'
description: Confer Technologies, Inc. was an enterprise endpoint security company that marketed what it called the "Converged Endpoint" — a single lightweight sensor combining attack prevention, detection, and incident response across endpoints, servers, cloud workloads, and mobile devices. The product gathered endpoint telemetry across the enterprise and applied data science to analyze attacker behavior and adapt automatically, positioned as an EDR and next-generation antivirus alternative for organizations without large security teams. Confer was venture-backed (Matrix Partners, Foundation Capital) and raised roughly $17M before being acquired by Carbon Black in 2016. Its site at confer.net began permanently redirecting to carbonblack.com by mid-2016 and the domain no longer resolves to a host. Carbon Black was subsequently acquired by VMware (2019) and then by Broadcom (2023). Confer never published a public developer portal, API documentation, or machine-readable API artifacts; this
  profile is retained as a historical record of an acquired company and has no live API surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/confer.png
layout: provider
modified: '2026-09-15'
name: Confer Technologies
nav: Providers
network: true
overview: Confer Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Security, Endpoint Security, and Cybersecurity.
random_paper: 37
score:
  band: minimal
  composite: 0.0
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/confer/confer-2026-07-25T210247.png
slug: confer
tags:
- Company
- B2B
- Security
- Endpoint Security
- Cybersecurity
- Endpoint Detection and Response
- Antivirus
- Acquired
- Defunct
---
