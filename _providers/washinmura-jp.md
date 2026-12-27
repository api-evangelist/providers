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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Washinmura services as listed on the provider's site.
  name: Washinmura API
  slug: washinmura-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/washinmura-jp/llms/washinmura-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/washinmura-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/washinmura-jp/a2a/washinmura-jp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/washinmura-jp-a2a.yml
- group: agent
  href: https://artifacts.apis.io/washinmura-jp/well-known/washinmura-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/washinmura-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/washinmura-jp/hosts/washinmura-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/washinmura-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/washinmura-jp/vendors/washinmura-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/washinmura-jp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.washinmura.jp/guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.washinmura.jp/guide/terms/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blog.washinmura.jp/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.washinmura.jp/news
- group: start
  title: ''
  type: Login
  url: https://api.washinmura.jp/login
- group: auth
  href: https://artifacts.apis.io/washinmura-jp/security/washinmura-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/washinmura-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://washinmura.jp/
created: '2026-11-28'
description: 和心村は千葉県富津市に位置する、猫と自然が共存する里山の宿泊施設です。古民家や北欧テント、BBQエリア、薪サウナなど多様な滞在体験を提供し、訪れる人々が自分のペースで自然と動物たちと触れ合える環境を整えています。地域の文化や自然を大切にしながら、リラックスできる空間と温かいおもてなしを通じて、持続可能な観光を推進しています。
image: https://www.washinmura.jp/inner-photos/village-aerial.jpg
layout: provider
modified: '2026-11-28'
name: 和心村
nav: Providers
network: true
overview: '和心村 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Travel, Japan, and Rural.


  和心村''s developer surface includes pricing and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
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
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 和心村 Domain Security
  slug: washinmura-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: washinmura-jp
tags:
- Company
- Hospitality
- Travel
- Japan
- Rural
website: https://washinmura.jp/
---
