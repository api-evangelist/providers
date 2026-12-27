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
  href: https://artifacts.apis.io/cleanenergyconnect-jp/hosts/cleanenergyconnect-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleanenergyconnect-jp-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://cleanenergyconnect.jp/security/
- group: company
  title: ''
  type: Newsroom
  url: https://cleanenergyconnect.jp/news
- group: auth
  href: https://artifacts.apis.io/cleanenergyconnect-jp/security/cleanenergyconnect-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanenergyconnect-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleanenergyconnect.jp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleanenergyconnect.jp/privacy/
- group: operate
  title: ''
  type: Support
  url: https://cleanenergyconnect.jp/business/certificate-support/
coverage:
  checked: '2026-12-13'
  detail: The provider's website offers no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://cleanenergyconnect.jp
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: 株式会社クリーンエナジーコネクトは、再生可能エネルギーの課題解決に特化したプロフェッショナルサービスを提供する企業です。電気小売供給の登録事業者ではありませんが、導入支援やコスト削減運用法のアドバイス、ソリューションのアレンジを顧客側に立って行います。持続可能なエネルギー活用を促進し、環境負荷低減とエネルギー効率向上を支援します。
image: https://cleanenergyconnect.jp/wp-content/uploads/2025/09/ogp.jpg
layout: provider
modified: '2026-12-13'
name: Cleanenergyconnect Jp
nav: Providers
network: true
overview: 'Cleanenergyconnect Jp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewables, Professional Services, and Japan.


  Cleanenergyconnect Jp''s developer surface includes support and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 13.2
      score: 10.2
      weight: 0.15
    base: 7.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.54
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
    developer_ergonomics: 4.7
    discoverability: 41.1
    operational_transparency: 9.5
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
  previous_composite: 7.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cleanenergyconnect Jp Domain Security
  slug: cleanenergyconnect-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cleanenergyconnect-jp
tags:
- Company
- Energy
- Renewables
- Professional Services
- Japan
website: https://cleanenergyconnect.jp
---
