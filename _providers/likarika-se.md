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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Likarika provides a web service platform; no public machine-readable API contract was found.
  name: Likarika API
  slug: likarika-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/likarika-se/llms/likarika-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/likarika-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/likarika-se/well-known/likarika-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/likarika-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/likarika-se/hosts/likarika-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/likarika-se-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://likarika.se/login
- group: auth
  href: https://artifacts.apis.io/likarika-se/security/likarika-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/likarika-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://likarika.se/
- group: docs
  title: ''
  type: Documentation
  url: https://likarika.se/funktioner
- group: start
  title: ''
  type: GettingStarted
  url: https://likarika.se/hur-det-fungerar
- group: operate
  title: ''
  type: Support
  url: https://likarika.se/faq
- group: company
  title: ''
  type: Blog
  url: https://likarika.se/blogg
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://likarika.se/integritetspolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://likarika.se/villkor
- group: auth
  href: https://artifacts.apis.io/likarika-se/security/likarika-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/likarika-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://likarika.se/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable API contract was discovered on the provider's hosts.
  evidence:
  - status: 404
    url: https://likarika.se/openapi.json
  - status: 404
    url: https://api.likarika.se/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lika Rika provides a shared household economy platform that helps families track income, expenses, budgets, and debts in real time. The web app offers automatic debt calculations, proportional and equal expense splitting, budgeting per category, and goal‑setting for savings such as vacations or renovations. Users can log in via Google, view detailed transaction histories, and generate visual reports of spending trends. The service aims to simplify joint financial management for couples and households, offering both free and premium features.
image: https://likarika.se/og-image.png
layout: provider
modified: '2026-11-15'
name: Lika Rika
nav: Providers
network: true
overview: 'Lika Rika is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Household, Budgeting, and Expense Sharing.


  Lika Rika''s developer surface includes documentation, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/likarika-se/likarika-se-2026-12-08T224717.png
security:
- kind: domain-security
  name: Lika Rika Domain Security
  slug: likarika-se-domain-security
  summary_line: TLSv1.3 · DMARC
slug: likarika-se
tags:
- Company
- Finance
- Household
- Budgeting
- Expense Sharing
- Sweden
website: https://likarika.se/
---
