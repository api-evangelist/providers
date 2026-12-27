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
- description: Help center providing FAQs and support articles for Pathao services.
  name: Pathao Help Center
  slug: pathao-help-center
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pathao/hosts/pathao-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pathao-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathao/vendors/pathao-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pathao-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pathao.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pathao.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.pathao.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.pathao.com/
- group: auth
  href: https://artifacts.apis.io/pathao/security/pathao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathao-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pathao.com
coverage:
  checked: '2026-12-18'
  detail: Help center provides documentation but no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://help.pathao.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Pathao is a Bangladeshi super app offering ride‑hailing, food delivery, courier, bike and car rentals, digital payments, and a marketplace. Founded in 2015, it has expanded to serve millions of users across Bangladesh, providing a platform for drivers, merchants, and consumers to connect. The company emphasizes safety, convenience, and local payment solutions, and operates a comprehensive help center, blog, and career portal. Pathao continues to innovate with new services and partnerships, aiming to be the leading on‑demand mobility and logistics provider in the region.
image: https://pathao.com/img/9f51802f95-pathao.webp
layout: provider
modified: '2026-12-18'
name: Pathao
nav: Providers
network: true
overview: 'Pathao is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Super App, Ride Hailing, Food Delivery, and Payments.


  Pathao''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bangladesh
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pathao Domain Security
  slug: pathao-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pathao
tags:
- Company
- Super App
- Ride Hailing
- Food Delivery
- Payments
website: https://www.pathao.com
---
