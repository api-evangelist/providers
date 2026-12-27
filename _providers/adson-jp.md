---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ADSON Agentic Access
  operation_count: 1
  slug: adson-jp-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Extract a public website into JSON with company/site intelligence.
  name: Japan Data API
  slug: japan-data-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/adson-jp/agentic-access/adson-jp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adson-jp-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adson-jp/rules/adson-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/adson-jp-rules.yml
- group: design
  href: https://artifacts.apis.io/adson-jp/errors/adson-jp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adson-jp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adson-jp/conformance/adson-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adson-jp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adson-jp/llms/adson-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adson-jp-llms.txt
- group: other
  href: https://artifacts.apis.io/adson-jp/hosts/adson-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adson-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/adson-jp/vendors/adson-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adson-jp-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.adson.jp/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.adson.jp/pricing
- group: auth
  href: https://artifacts.apis.io/adson-jp/security/adson-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adson-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adson.jp/
- group: other
  href: https://artifacts.apis.io/adson-jp/privacy/adson-jp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adson-jp-privacy-policy.yml
created: '2026-11-01'
description: ADSON株式会社は、2020年に東京で設立されたデザイン・開発・事業運営の会社です。アプリ開発、ブランド、メディア、データ提供など多岐にわたるサービスを展開し、AI・WebアプリやデータAPIを提供しています。無料相談や問い合わせ窓口も設け、顧客のアイデアを形にすることをミッションとしています。
image: https://adson.jp/images/ADSON%E3%83%96%E3%83%A9%E3%83%B3%E3%83%89%E3%83%AD%E3%82%B4%E5%8E%9F%E6%9C%AC.png
layout: provider
modified: '2026-11-01'
name: ADSON
nav: Providers
network: true
overview: 'ADSON is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Development, Media, and Data.


  The ADSON catalog on APIs.io includes 1 Spectral governance ruleset.


  ADSON''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: ADSON Plans Pricing
  plan_count: 2
  slug: adson-jp-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: ADSON Rate Limits
  slug: adson-jp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: ADSON API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: adson-jp-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.5
    catalog_earned_first_party: 20.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adson-jp/adson-jp-2026-12-08T091240.png
security:
- kind: authentication
  name: ADSON Authentication
  slug: adson-jp-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ADSON Domain Security
  slug: adson-jp-domain-security
  summary_line: TLSv1.3
slug: adson-jp
tags:
- Company
- Design
- Development
- Media
- Data
- Artificial Intelligence
website: https://adson.jp/
---
