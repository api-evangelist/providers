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
- description: API documentation referenced but no machine-readable contract found
  name: HappyFresh API
  slug: happyfresh-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/happyfresh/hosts/happyfresh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happyfresh-hosts.yml
- group: other
  href: https://artifacts.apis.io/happyfresh/vendors/happyfresh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happyfresh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/happyfresh/security/happyfresh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happyfresh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.happyfresh.id
- group: docs
  title: ''
  type: Documentation
  url: https://help.happyfresh.com/id/?lang=id
- group: company
  title: ''
  type: Blog
  url: https://www.happyfresh.id/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.happyfresh.com/terms?c=id
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.happyfresh.com/privacy?c=id
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://help.happyfresh.com/mcp
  - status: 403
    url: https://www.happyfresh.id/mcp
  - status: 200
    url: https://www.happyfresh.id
  - status: 403
    url: https://equityzen.com/company/happyfresh
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HappyFresh is an online grocery shopping platform operating in Indonesia, Malaysia, Thailand, and the Philippines. It partners with major supermarkets and retailers to deliver fresh produce, pantry items, and household goods directly to customers' doors, often on the same day. The service offers a mobile app and website where users can browse products, select delivery slots, and pay via cards or e‑wallets. HappyFresh emphasizes convenience, a wide product selection, and contact‑less delivery, aiming to simplify everyday shopping for busy consumers.
image: https://d12man5gwydfvl.cloudfront.net/landing/preview.png
layout: provider
modified: '2026-12-03'
name: Happyfresh
nav: Providers
network: true
overview: 'Happyfresh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, E-Commerce, Delivery, and Southeast Asia.


  Happyfresh''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.61
  coverage:
    artifact_dirs: 10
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/happyfresh/happyfresh-2026-12-08T213913.png
security:
- kind: domain-security
  name: Happyfresh Domain Security
  slug: happyfresh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: happyfresh
tags:
- Company
- Grocery
- E-Commerce
- Delivery
- Southeast Asia
website: https://www.happyfresh.id
---
