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
- group: agent
  href: https://artifacts.apis.io/sushi-tanji-com/llms/sushi-tanji-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sushi-tanji-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sushi-tanji-com/hosts/sushi-tanji-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sushi-tanji-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sushi-tanji.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/sushi-tanji-com/security/sushi-tanji-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sushi-tanji-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sushi-tanji.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://sushi-tanji.com/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: 奥赤坂 鮨 淡師は東京・赤坂に位置する高級寿司店です。徒歩7分の好立地にカウンター8席を備え、江戸前鮨を提供します。おまかせコースは24,000円（税込・サービス料込）で、赤酢のシャリと熟成ネタ、食後の茶室で抹茶も楽しめます。公式サイトでは予約やメニュー、店舗情報が掲載されており、Instagramや食べログなどでも情報発信しています。
image: https://sushi-tanji.com/wp-content/uploads/2026/11/og-default-1200x630.jpg
layout: provider
modified: '2026-11-25'
name: 奥赤坂 鮨 淡師
nav: Providers
network: true
overview: 奥赤坂 鮨 淡師 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SUSHI, Restaurant, Japan, Tokyo, and Sushi Restaurant.
random_paper: 19
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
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
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 奥赤坂 鮨 淡師 Domain Security
  slug: sushi-tanji-com-domain-security
  summary_line: no transport/DNS hardening detected
slug: sushi-tanji-com
tags:
- SUSHI
- Restaurant
- Japan
- Tokyo
- Sushi Restaurant
website: https://sushi-tanji.com/
---
