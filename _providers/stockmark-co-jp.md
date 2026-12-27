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
  href: https://artifacts.apis.io/stockmark-co-jp/hosts/stockmark-co-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stockmark-co-jp-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://stockmark.co.jp/security/
- group: company
  title: ''
  type: Newsroom
  url: https://stockmark.co.jp/news/
- group: auth
  href: https://artifacts.apis.io/stockmark-co-jp/security/stockmark-co-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stockmark-co-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stockmark.co.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://stockmark.co.jp/solution/
- group: docs
  title: ''
  type: APIReference
  url: https://stockmark.co.jp/solution/
- group: start
  title: ''
  type: GettingStarted
  url: https://stockmark.co.jp/solution/
- group: company
  title: ''
  type: Blog
  url: https://stockmark-tech.hatenablog.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stockmark.co.jp/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stockmark.co.jp/privacy/
- group: commercial
  href: https://artifacts.apis.io/stockmark-co-jp/terms/stockmark-co-jp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stockmark-co-jp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stockmark-co-jp/privacy/stockmark-co-jp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stockmark-co-jp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stockmark-co-jp/eligibility/stockmark-co-jp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stockmark-co-jp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/stockmark-co-jp/data-license/stockmark-co-jp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stockmark-co-jp-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: The solution page provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://stockmark.co.jp/solution/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Stockmark株式会社は、AIを活用した価値創造の仕組みを再発明することをミッションとする日本のテクノロジー企業です。AI SaaS・PaaS事業を通じて、企業の業務プロセスを再設計し、暗黙知を資産化するソリューションを提供しています。データの構造化やナレッジグラフ構築など、組織の情報資産化を支援し、業務効率化とイノベーション創出を実現します。
image: https://stockmark.co.jp/wp/wp-content/uploads/2026/06/stockmark_ogp.png
layout: provider
modified: '2026-10-18'
name: Stockmark
nav: Providers
network: true
overview: 'Stockmark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Software-as-a-Service, Platform-as-a-Service, Knowledge Management, and Japan.


  Stockmark''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 41.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stockmark-co-jp/stockmark-co-jp-2026-11-03T143836.png
security:
- kind: domain-security
  name: Stockmark Domain Security
  slug: stockmark-co-jp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stockmark-co-jp
tags:
- Artificial Intelligence
- Software-as-a-Service
- Platform-as-a-Service
- Knowledge Management
- Japan
website: https://stockmark.co.jp/
---
