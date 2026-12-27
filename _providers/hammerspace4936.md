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
- description: Unified data management and storage platform API (documentation only, no machine-readable spec discovered).
  name: Hammerspace API
  slug: hammerspace-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hammerspace4936/vendors/hammerspace4936-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hammerspace4936-vendors.yml
- group: agent
  href: https://artifacts.apis.io/hammerspace4936/llms/hammerspace4936-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hammerspace4936-llms.txt
- group: other
  href: https://artifacts.apis.io/hammerspace4936/hosts/hammerspace4936-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hammerspace4936-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hammer-space
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hammerspace.com/
- group: auth
  href: https://artifacts.apis.io/hammerspace4936/security/hammerspace4936-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hammerspace4936-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hammerspace.com
coverage:
  checked: '2026-12-03'
  detail: Documentation is publicly available at https://docs.hammerspace.com/ but no machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.hammerspace.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hammerspace provides a unified data management and storage platform for AI and high‑performance computing. It abstracts storage across on‑premises, cloud and hybrid environments, enabling seamless data access, orchestration, and acceleration for AI training, inference and enterprise workloads. The solution combines data unification, intelligence, and orchestration to simplify data movement and improve performance across diverse storage systems.
image: https://hammerspace.com/wp-content/uploads/Hammerspace-OG-26.webp
layout: provider
modified: '2026-12-03'
name: Hammerspace
nav: Providers
network: true
overview: 'Hammerspace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Storage, Data Management, Artificial Intelligence, High Performance Computing, and Hybrid Cloud.


  Hammerspace''s developer surface includes documentation and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 8.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hammerspace4936/hammerspace4936-2026-12-08T213912.png
security:
- kind: domain-security
  name: Hammerspace Domain Security
  slug: hammerspace4936-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hammerspace4936
tags:
- Storage
- Data Management
- Artificial Intelligence
- High Performance Computing
- Hybrid Cloud
website: https://hammerspace.com
---
