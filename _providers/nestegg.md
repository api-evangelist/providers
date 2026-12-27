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
  href: https://artifacts.apis.io/nestegg/hosts/nestegg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nestegg-hosts.yml
- group: other
  href: https://artifacts.apis.io/nestegg/vendors/nestegg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nestegg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.nestegg.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://community.nestegg.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://community.nestegg.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://nestegg.ai/team/
- group: company
  title: ''
  type: Blog
  url: https://nestegg.ai/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.nestegg.ai/
- group: auth
  href: https://artifacts.apis.io/nestegg/security/nestegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nestegg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestegg.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://nestegg.ai
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: NestEgg matches UK credit union members with affordable loans, acting as a free broker that does not lend directly. It offers loans from £200 to £25,000, supports all credit histories, and does not affect credit scores. The service is funded by credit unions that pay a fee only when a loan is made, providing a not‑for‑profit, transparent lending marketplace for consumers in the United Kingdom.
image: https://nestegg.ai/wp-content/uploads/2025/08/notice-of-correction-1024x576.jpg
layout: provider
modified: '2026-10-21'
name: NestEgg
nav: Providers
network: true
overview: 'NestEgg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Credit Union, and United Kingdom.


  NestEgg''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nestegg/nestegg-2026-11-03T140106.png
security:
- kind: domain-security
  name: NestEgg Domain Security
  slug: nestegg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nestegg
tags:
- Company
- Fintech
- Lending
- Credit Union
- United Kingdom
website: https://nestegg.ai
---
