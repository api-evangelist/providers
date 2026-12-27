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
  href: https://artifacts.apis.io/zooplus/hosts/zooplus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zooplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/zooplus/vendors/zooplus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zooplus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zooplus.com/info/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.zooplus.com/en/support/home
- group: auth
  title: ''
  type: Security
  url: https://www.zooplus.com/info/about/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zooplus.com/content/privacy
- group: auth
  href: https://artifacts.apis.io/zooplus/security/zooplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zooplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zooplus.com
coverage:
  checked: '2026-12-15'
  detail: Zooplus does not provide a public developer program or API documentation.
  evidence:
  - status: 0
    url: https://api.zooplus.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Zooplus SE operates Europe’s leading online pet shop, offering a wide range of pet food, supplies and accessories for dogs, cats, birds, fish and small animals. The platform provides a comprehensive e‑commerce experience with next‑day delivery, a large product catalog, and dedicated services for pet owners across multiple European markets.
image: https://uxt-components-prod.mediazs.com/shop-home/zooplus/images/logo-social.png
layout: provider
modified: '2026-12-15'
name: Zooplus
nav: Providers
network: true
overview: 'Zooplus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Pets, Online Shopping, and Retail.


  Zooplus'' developer surface includes support and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zooplus Domain Security
  slug: zooplus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zooplus
tags:
- Company
- E-Commerce
- Pets
- Online Shopping
- Retail
website: https://zooplus.com
---
