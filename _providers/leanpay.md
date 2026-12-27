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
- description: API integration documentation for Leanpay, describing available endpoints for merchants and developers.
  name: Leanpay API
  slug: leanpay-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/leanpay/hosts/leanpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leanpay-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leanpay.com/
- group: auth
  href: https://artifacts.apis.io/leanpay/security/leanpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leanpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leanpay.com
- group: company
  title: ''
  type: Blog
  url: https://leanpay.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leanpay.com/privacy-policy/
- group: other
  title: ''
  type: CookiesPolicy
  url: https://leanpay.com/cookies-policy/
- group: company
  title: ''
  type: Careers
  url: https://leanpay.com/careers/
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@leanpay.com
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://leanpay.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Leanpay is a regulated Buy Now Pay Later (BNPL) fintech company headquartered in the UK, offering responsible installment financing for purchases of any size. It operates across several European markets including Slovenia, Romania, and the UK, providing digital loan products, credit insurance, and merchant support through an omnichannel platform. Leanpay emphasizes transparent pricing, deep credit checks, and compliance with local financial regulations, aiming to empower consumers and merchants with flexible, fairly priced financing solutions.
image: http://leanpay.com/resources/images/default_share_image.jpg
layout: provider
modified: '2026-12-05'
name: Leanpay
nav: Providers
network: true
overview: 'Leanpay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Buy Now Pay Later, Payments, Europe, and Lending.


  Leanpay''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leanpay/leanpay-2026-12-08T224205.png
security:
- kind: domain-security
  name: Leanpay Domain Security
  slug: leanpay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leanpay
tags:
- Fintech
- Buy Now Pay Later
- Payments
- Europe
- Lending
website: https://leanpay.com
---
