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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/enscon-ai/security/enscon-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/enscon-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enscon-ai/well-known/enscon-ai-sme-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enscon-ai-sme-security.txt
- group: auth
  href: https://artifacts.apis.io/enscon-ai/well-known/enscon-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enscon-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/enscon-ai/well-known/enscon-ai-game-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enscon-ai-game-security.txt
- group: auth
  href: https://artifacts.apis.io/enscon-ai/well-known/enscon-ai-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enscon-ai-console-security.txt
- group: auth
  href: https://artifacts.apis.io/enscon-ai/well-known/enscon-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enscon-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/enscon-ai/well-known/enscon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enscon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/enscon-ai/hosts/enscon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enscon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/enscon-ai/vendors/enscon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enscon-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enscon.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enscon.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://enscon.ai/press
- group: company
  title: ''
  type: Blog
  url: https://enscon.ai/blog
- group: auth
  href: https://artifacts.apis.io/enscon-ai/security/enscon-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enscon-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enscon-ai/security/enscon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enscon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enscon.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://enscon.ai/
  reason: no-developer-program
  state: none
created: '2026-11-06'
description: ENSCON AI 是一家提供 AI 代工服務的隱形冠軍，專注於將 LINE 對話、會議錄音、Excel、政府公告等資料交由 AI 團隊處理，最終交付網站、App、會議記錄、LINE AI 客服及免費工具。公司創辦人親自走訪高雄、屏東、台南等工廠，協助傳統產業完成 AI 轉型。服務範圍涵蓋 AI 團隊代處理、網站與 App 開發、AI 會議記錄、LINE AI 客服及免費線上工具，致力於降低中小企業 AI 採用門檻，提供快速、可靠的 AI 解決方案。
image: https://enscon.ai/assets/og-cover-20261004.png
layout: provider
modified: '2026-11-06'
name: ENSCON AI
nav: Providers
network: true
overview: 'ENSCON AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Outsourcing, Taiwan, and Enterprise.


  ENSCON AI''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.8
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
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ENSCON AI Domain Security
  slug: enscon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ENSCON AI Vulnerability Disclosure
  slug: enscon-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enscon-ai
tags:
- Artificial Intelligence
- Automation
- Outsourcing
- Taiwan
- Enterprise
website: https://enscon.ai/
---
