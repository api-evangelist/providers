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
api_count: 1
apis:
- description: Singlera provides a developer portal for its genomics services, but no public machine‑readable API contract was found.
  name: Singlera API
  slug: singlera-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/singlera/hosts/singlera-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/singlera-hosts.yml
- group: other
  href: https://artifacts.apis.io/singlera/vendors/singlera-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/singlera-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.singlera.com/get-started
- group: auth
  href: https://artifacts.apis.io/singlera/security/singlera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singlera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.singlera.com
- group: company
  title: ''
  type: About
  url: https://www.singlera.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.singlera.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://www.singlera.com/newsroom
- group: other
  title: ''
  type: Publications
  url: https://www.singlera.com/publications
- group: company
  title: ''
  type: Careers
  url: https://www.singlera.com/career
coverage:
  checked: '2026-12-21'
  detail: Developer portal pages exist but no OpenAPI or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.singlera.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Singlera Genomics Inc. is a precision diagnostics company founded in 2014, specializing in liquid biopsy and early cancer detection through circulating tumor DNA methylation analysis. It offers a portfolio of products such as mTitan, mGuard, MONOD, PDAC, and others for cancer screening, diagnosis, and monitoring. The firm collaborates on research projects, holds patents, and provides services worldwide, aiming to improve health outcomes via advanced molecular diagnostics.
image: http://static1.squarespace.com/static/654008f79d24380458948147/t/65a460cacfa3e928f07128e0/1705271498582/%E9%B9%8D%E8%BF%9C%E7%94%9F%E7%89%A9%E5%BD%A9%E8%89%B2logo%E9%80%8F%E6%98%8E%E5%BA%95_%E8%8B%B1%E6%96%87.png?format=1500w
layout: provider
modified: '2026-12-21'
name: Singlera
nav: Providers
network: true
overview: 'Singlera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Diagnostics, Liquid Biopsy, and Cancer Detection.


  Singlera''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Singlera Domain Security
  slug: singlera-domain-security
  summary_line: TLSv1.3 · HSTS
slug: singlera
tags:
- Company
- Genomics
- Diagnostics
- Liquid Biopsy
- Cancer Detection
website: https://www.singlera.com
---
