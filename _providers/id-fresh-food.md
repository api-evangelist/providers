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
  href: https://artifacts.apis.io/id-fresh-food/hosts/id-fresh-food-hosts.yml
  title: ''
  type: Hosts
  url: hosts/id-fresh-food-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.idfreshfood.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.idfreshfood.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.idfreshfood.com/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/idfreshfood
- group: auth
  href: https://artifacts.apis.io/id-fresh-food/security/id-fresh-food-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/id-fresh-food-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.idfreshfood.com/
coverage:
  checked: '2026-12-04'
  detail: iD Fresh Food is a food e‑commerce company with no public developer API.
  evidence:
  - status: 200
    url: https://www.idfreshfood.com/
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: iD Fresh Food provides ready‑to‑cook Indian food products, offering a range of fresh, frozen and instant meals such as idli‑dosa batter, organic snacks, protein batters, and traditional breads. The company serves customers in India, the UAE and other markets, focusing on wholesome, convenient meals that preserve authentic flavors while meeting modern lifestyle needs. Their platform includes an online shop, detailed product information, and a commitment to quality and transparency.
layout: provider
modified: '2026-12-03'
name: iD Fresh Food
nav: Providers
network: true
overview: iD Fresh Food is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Indian, Ready-to-cook, and E-Commerce.
random_paper: 15
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 8.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.14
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
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/id-fresh-food/id-fresh-food-2026-12-08T215829.png
security:
- kind: domain-security
  name: iD Fresh Food Domain Security
  slug: id-fresh-food-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: id-fresh-food
tags:
- Company
- Food
- Indian
- Ready-to-cook
- E-Commerce
website: https://www.idfreshfood.com/
---
