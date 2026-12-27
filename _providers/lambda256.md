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
- description: Enterprise blockchain data infrastructure API suite offering Data API, Wallet Node RPC, and Datashare services.
  name: Lambda256 API
  slug: lambda256-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lambda256/hosts/lambda256-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lambda256-hosts.yml
- group: other
  href: https://artifacts.apis.io/lambda256/vendors/lambda256-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lambda256-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lambda256/security/lambda256-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lambda256-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/lambda256
coverage:
  checked: '2026-12-05'
  detail: Provider's website lists API products but no machine‑readable OpenAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://www.lambda256.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lambda256 is a technology company focused on providing secure, scalable cloud computing solutions. It offers a suite of APIs for managing serverless functions, data pipelines, and infrastructure automation. The company emphasizes strong security practices, compliance with industry standards, and developer-friendly tooling. While detailed public documentation is limited, Lambda256 positions itself as a partner for enterprises seeking to modernize their cloud workloads with flexible, pay-as-you-go services.
layout: provider
modified: '2026-12-05'
name: Lambda256
nav: Providers
network: true
overview: Lambda256 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 6
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/lambda256/lambda256-2026-12-08T223851.png
security:
- kind: domain-security
  name: Lambda256 Domain Security
  slug: lambda256-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lambda256
tags:
- Company
website: https://equityzen.com/company/lambda256
---
