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
  href: https://artifacts.apis.io/hello-divorce/hosts/hello-divorce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hello-divorce-hosts.yml
- group: other
  href: https://artifacts.apis.io/hello-divorce/vendors/hello-divorce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hello-divorce-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.hellodivorce.com/login
- group: auth
  href: https://artifacts.apis.io/hello-divorce/security/hello-divorce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-divorce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellodivorce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellodivorce.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellodivorce.com/privacy-policy
coverage:
  checked: '2026-12-03'
  detail: The provider's public website and developer pages contain human‑readable documentation but no published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after probing common spec locations.
  evidence:
  - status: 404
    url: https://api.hellodivorce.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hello Divorce provides an online platform that simplifies the divorce process by offering self‑service legal forms, guided planning tools, and access to independent attorneys. Users can complete divorce paperwork, understand state‑specific requirements, and manage costs without traditional law‑firm fees. The service emphasizes transparency, affordability, and a digital experience that helps couples navigate divorce efficiently and securely.
layout: provider
modified: '2026-12-03'
name: Hello Divorce
nav: Providers
network: true
overview: Hello Divorce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Divorce, Legal Tech, Online-Services, and Self-Service.
random_paper: 5
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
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
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hello-divorce/hello-divorce-2026-12-08T214245.png
security:
- kind: domain-security
  name: Hello Divorce Domain Security
  slug: hello-divorce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hello-divorce
tags:
- Company
- Divorce
- Legal Tech
- Online-Services
- Self-Service
website: https://hellodivorce.com/
---
