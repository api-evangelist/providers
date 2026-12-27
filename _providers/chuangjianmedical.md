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
  href: https://artifacts.apis.io/chuangjianmedical/hosts/chuangjianmedical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chuangjianmedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/chuangjianmedical/vendors/chuangjianmedical-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chuangjianmedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chuangjianmedical/security/chuangjianmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chuangjianmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/chuangjianmedical
- group: company
  title: ''
  type: Website
  url: https://en.hbzjmedical.com
coverage:
  checked: '2026-10-08'
  detail: No public developer program or API documentation found for Chuangjianmedical.
  evidence:
  - status: unreachable
    url: https://www.chuangjianmedical.com
  reason: no-developer-program
  state: none
created: '2026-10-08'
description: Chuangjianmedical, also known as Hubei Zhongjian Medical Products Co., Ltd., is a Chinese medical supplies manufacturer founded in 2005. It produces custom medical gauze, bandages, wound care and related consumables, serving hospitals and clinics with sterile‑graded products. The company employs around 700 staff and has a registered capital of 56 million yuan.
layout: provider
modified: '2026-10-08'
name: Chuangjianmedical
nav: Providers
network: true
overview: Chuangjianmedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 7
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chuangjianmedical/chuangjianmedical-2026-11-03T124126.png
security:
- kind: domain-security
  name: Chuangjianmedical Domain Security
  slug: chuangjianmedical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chuangjianmedical
tags:
- Company
website: https://equityzen.com/company/chuangjianmedical
---
