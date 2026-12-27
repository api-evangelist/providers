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
  href: https://artifacts.apis.io/encellin/hosts/encellin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/encellin-hosts.yml
- group: other
  href: https://artifacts.apis.io/encellin/vendors/encellin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/encellin-vendors.yml
- group: auth
  href: https://artifacts.apis.io/encellin/security/encellin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/encellin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.encellin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.encellin.com/technology
- group: docs
  title: ''
  type: APIReference
  url: https://www.encellin.com/technology
- group: company
  title: ''
  type: Blog
  url: https://www.encellin.com/blog
coverage:
  checked: '2026-12-01'
  detail: The Encellin website provides documentation but no public OpenAPI or other machine‑readable specification was found.
  evidence:
  - status: 200
    url: https://www.encellin.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Encellin is a biotechnology company developing encapsulated cell replacement therapies. Their platform enables living medicines that can be programmed to produce therapeutic proteins inside the body, targeting endocrine disorders such as type 1 diabetes. Encellin’s modular system, ENCRT, protects therapeutic cells within a biocompatible capsule, allowing safe, long‑term delivery without the need for immunosuppression. The company reports early clinical data and aims to expand to other disease areas, positioning itself at the intersection of cell therapy, bio‑engineering, and digital health.
image: http://static1.squarespace.com/static/5ff5050a63b54519309d6014/t/67d1af469d89b76d46ddc0eb/1741795142358/encellin_logo.png?format=1500w
layout: provider
modified: '2026-12-01'
name: Encellin
nav: Providers
network: true
overview: 'Encellin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Living Medicine, and Endocrine Disorders.


  Encellin''s developer surface includes documentation, API reference, engineering blog, and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Encellin Domain Security
  slug: encellin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: encellin
tags:
- Company
- Biotechnology
- Cell Therapy
- Living Medicine
- Endocrine Disorders
website: https://www.encellin.com/
---
