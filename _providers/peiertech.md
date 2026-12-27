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
  href: https://artifacts.apis.io/peiertech/hosts/peiertech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peiertech-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.peiertech.com/
- group: auth
  href: https://artifacts.apis.io/peiertech/security/peiertech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peiertech-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.peiertech.com/news/?57_70.html
coverage:
  checked: '2026-12-23'
  detail: Peiertech (Jiangyin Peier Technology Co., Ltd.) is a Nitinol wire/tube and medical-device contract manufacturer whose www.peiertech.com site carries only product, about, news and contact pages, with no developer, API, docs or llms.txt path (404s) and no answering api.peiertech.com host.
  evidence:
  - status: 200
    url: https://www.peiertech.com/
  - status: 404
    url: https://www.peiertech.com/docs
  - status: 404
    url: https://www.peiertech.com/api
  - status: 404
    url: http://www.peiertech.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Peiertech (Jiangyin Peier Technology Co., Ltd., 江阴佩尔科技有限公司), founded in 2002, is a Chinese Nitinol materials and precision-processing manufacturer producing Nitinol wire, tubing, flat wire, actuating wire, ropes and cables, and providing contract manufacturing for medical devices such as stents and guide tubes: laser cutting, laser welding, laser marking, shapesetting, electropolishing and cleanroom assembly. It is a materials and OEM manufacturing business and publishes no developer program, API documentation or machine-readable API contract.'
layout: provider
modified: '2026-12-23'
name: Peiertech
nav: Providers
network: true
overview: Peiertech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Medical Devices, Nitinol, and Materials.
random_paper: 33
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peiertech Domain Security
  slug: peiertech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peiertech
tags:
- Company
- Manufacturing
- Medical Devices
- Nitinol
- Materials
- Contract Manufacturing
- China
website: https://www.peiertech.com/
---
