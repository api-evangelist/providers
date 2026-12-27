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
  href: https://artifacts.apis.io/kooyo/hosts/kooyo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kooyo-hosts.yml
- group: other
  href: https://artifacts.apis.io/kooyo/vendors/kooyo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kooyo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kooyo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kooyo.com/privacypolicy
- group: company
  title: ''
  type: Newsroom
  url: https://www.kooyo.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.kooyo.com/team
- group: auth
  href: https://artifacts.apis.io/kooyo/security/kooyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kooyo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kooyo.com
coverage:
  checked: '2026-12-05'
  detail: The main website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.kooyo.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Kooyo® is a California‑based company founded in 2019 that develops functional food products, including the One Series and CBD Series. The brand focuses on scientific research, high‑quality ingredients, and portable packaging designed for active lifestyles. With a team of scientists and innovators, Kooyo holds over a dozen exclusive R&D patents and is pursuing many more, aiming to become a global leader in functional nutrition. The website highlights its product lines, scientific advisory board, and commitment to health‑focused innovation.
layout: provider
modified: '2026-12-05'
name: Kooyo
nav: Providers
network: true
overview: Kooyo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Functional Food, Nutrition, Health Tech, and CBD.
random_paper: 1
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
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
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kooyo/kooyo-2026-12-08T223340.png
security:
- kind: domain-security
  name: Kooyo Domain Security
  slug: kooyo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: kooyo
tags:
- Company
- Functional Food
- Nutrition
- Health Tech
- CBD
website: https://www.kooyo.com
---
