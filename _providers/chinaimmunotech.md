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
  href: https://artifacts.apis.io/chinaimmunotech/hosts/chinaimmunotech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chinaimmunotech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/chinaimmunotech/security/chinaimmunotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinaimmunotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bristarimmunotech.com
coverage:
  checked: '2026-10-08'
  detail: The homepage returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.bristarimmunotech.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: China Immunotech (华夏英泰(北京)生物技术有限公司) is a Beijing‑based biotechnology company founded in March 2018. It focuses on innovative gene‑edited T‑cell immunotherapy products, including CAR‑T and TCR‑T platforms (STAR‑T and enTCR‑T), targeting solid tumours, haematological malignancies and viral infections. The firm aims to translate cutting‑edge research from Tsinghua University into commercial therapies for unmet clinical needs.
layout: provider
modified: '2026-10-08'
name: Chinaimmunotech
nav: Providers
network: true
overview: Chinaimmunotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 36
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
    regions:
    - greater-china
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
screenshot: https://apis.io/screenshots/chinaimmunotech/chinaimmunotech-2026-11-03T124043.png
security:
- kind: domain-security
  name: Chinaimmunotech Domain Security
  slug: chinaimmunotech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chinaimmunotech
tags:
- Company
website: https://www.bristarimmunotech.com
---
