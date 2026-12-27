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
  href: https://artifacts.apis.io/kyoritsu-holdings-co/hosts/kyoritsu-holdings-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kyoritsu-holdings-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyoritsu-holdings-co/vendors/kyoritsu-holdings-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kyoritsu-holdings-co-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://kyoritsu-holdings.co.jp/news/2026.html
- group: auth
  href: https://artifacts.apis.io/kyoritsu-holdings-co/security/kyoritsu-holdings-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyoritsu-holdings-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kyoritsu-holdings.co.jp
coverage:
  checked: '2026-12-14'
  detail: Home page returns a JavaScript shell with no machine-readable documentation
  evidence:
  - status: 200
    url: https://kyoritsu-holdings.co.jp
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Kyoritsu Holdings Co., known in Japanese as 共立ホールディングス株式会社, is a diversified holding company headquartered in Japan. It operates across multiple sectors including pharmaceuticals, chemical manufacturing, and technology services, overseeing subsidiaries such as Kyoritsu Pharmaceutical Co., Ltd. and Japan Calmic Co., Ltd. The company’s official website provides corporate information, news releases, investor relations, and details about its group companies, reflecting its role in the Japanese market and its commitment to innovation and corporate governance.
image: https://kyoritsu-holdings.co.jp/l7oaqs00000000ro-img/l7oaqs00000000rw.jpg
layout: provider
modified: '2026-12-14'
name: Kyoritsu Holdings Co
nav: Providers
network: true
overview: Kyoritsu Holdings Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Holding, Pharmaceuticals, Technology, and Japan.
random_paper: 22
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.74
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kyoritsu Holdings Co Domain Security
  slug: kyoritsu-holdings-co-domain-security
  summary_line: TLSv1.3
slug: kyoritsu-holdings-co
tags:
- Company
- Holding
- Pharmaceuticals
- Technology
- Japan
website: https://kyoritsu-holdings.co.jp
---
