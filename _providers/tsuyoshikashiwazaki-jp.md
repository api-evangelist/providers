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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://tsuyoshikashiwazaki.jp/sitepolicy/
- group: agent
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/llms/tsuyoshikashiwazaki-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tsuyoshikashiwazaki-jp-llms.txt
- group: auth
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/well-known/tsuyoshikashiwazaki-jp-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsuyoshikashiwazaki-jp-www-security.txt
- group: auth
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/well-known/tsuyoshikashiwazaki-jp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsuyoshikashiwazaki-jp-security.txt
- group: auth
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/well-known/tsuyoshikashiwazaki-jp-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tsuyoshikashiwazaki-jp-api-security.txt
- group: agent
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/well-known/tsuyoshikashiwazaki-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tsuyoshikashiwazaki-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/hosts/tsuyoshikashiwazaki-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tsuyoshikashiwazaki-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/vendors/tsuyoshikashiwazaki-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tsuyoshikashiwazaki-jp-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tsuyoshikashiwazaki.jp/privacypolicy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tsuyoshikashiwazaki.jp/news/
- group: company
  title: ''
  type: Blog
  url: https://www.tsuyoshikashiwazaki.jp/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TsuyoshiKashiwazaki
- group: auth
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/security/tsuyoshikashiwazaki-jp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tsuyoshikashiwazaki-jp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tsuyoshikashiwazaki-jp/security/tsuyoshikashiwazaki-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tsuyoshikashiwazaki-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tsuyoshikashiwazaki.jp/
coverage:
  checked: '2026-11-27'
  detail: API spec endpoints returned HTTP 526 errors, no machine‑readable OpenAPI/AsyncAPI/GraphQL contracts were found.
  evidence:
  - status: 526
    url: https://api.tsuyoshikashiwazaki.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: SEO対策研究室は、柏崎剛が運営する日本のSEO・マーケティング専門サイトです。27年のWebプログラミング経験を活かし、SEO対策、MEO、コンテンツ生成ツール、無料システムツール、コンサルティングサービスを提供しています。株式会社コンテンシャルの代表取締役でもあり、複数の法人でSEO顧問を務め、特許取得やAI連携サービスも展開しています。
image: https://www.tsuyoshikashiwazaki.jp/wp-content/uploads/2025/07/20250708-084531-c4b6c357.png
layout: provider
modified: '2026-11-27'
name: SEO対策研究室
nav: Providers
network: true
overview: 'SEO対策研究室 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, MEO, and UX/UI.


  SEO対策研究室''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 9.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SEO対策研究室 Domain Security
  slug: tsuyoshikashiwazaki-jp-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: SEO対策研究室 Vulnerability Disclosure
  slug: tsuyoshikashiwazaki-jp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tsuyoshikashiwazaki-jp
tags:
- SEO
- MEO
- UX/UI
website: https://tsuyoshikashiwazaki.jp/
---
