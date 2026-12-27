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
- description: ProdPerfect provides an API for autonomous testing of legacy systems, described in their developer documentation.
  name: ProdPerfect API
  slug: prodperfect-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/prodperfect/hosts/prodperfect-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prodperfect-hosts.yml
- group: other
  href: https://artifacts.apis.io/prodperfect/vendors/prodperfect-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prodperfect-vendors.yml
- group: build
  href: https://artifacts.apis.io/prodperfect/packages/prodperfect-packages.yml
  title: ''
  type: SDKs
  url: packages/prodperfect-packages.yml
- group: build
  href: https://artifacts.apis.io/prodperfect/packages/prodperfect-packages.yml
  title: ''
  type: Packages
  url: packages/prodperfect-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://prodperfect.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProdPerfect
- group: auth
  href: https://artifacts.apis.io/prodperfect/security/prodperfect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodperfect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prodperfect.com/
coverage:
  checked: '2026-12-20'
  detail: Developer docs at https://prodperfect.com/docs return HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://prodperfect.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-19'
description: ProdPerfect provides AI‑powered autonomous testing for mainframe and legacy modernization projects. Their platform discovers functional workflows, generates plain‑English test cases, runs self‑healing test automation, and integrates results into CI/CD pipelines, helping enterprises accelerate testing cycles, reduce migration costs, and improve coverage.
layout: provider
modified: '2026-12-19'
name: ProdPerfect
nav: Providers
network: true
overview: 'ProdPerfect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Testing, Legacy Modernization, and Automation.


  ProdPerfect''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProdPerfect Domain Security
  slug: prodperfect-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prodperfect
tags:
- Company
- Artificial Intelligence
- Testing
- Legacy Modernization
- Automation
website: https://prodperfect.com/
---
