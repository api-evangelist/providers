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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sodatsu-mitsumori-net/well-known/sodatsu-mitsumori-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sodatsu-mitsumori-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/sodatsu-mitsumori-net/hosts/sodatsu-mitsumori-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sodatsu-mitsumori-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/sodatsu-mitsumori-net/vendors/sodatsu-mitsumori-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sodatsu-mitsumori-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sodatsu-mitsumori.net/terms/
- group: auth
  title: ''
  type: Security
  url: https://sodatsu-mitsumori.net/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sodatsu-mitsumori.net/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://sodatsu-mitsumori.net/news/
- group: start
  title: ''
  type: Login
  url: https://app.sodatsu-mitsumori.net/login
- group: company
  title: ''
  type: Blog
  url: https://blog.sodatsu-mitsumori.net/
- group: auth
  href: https://artifacts.apis.io/sodatsu-mitsumori-net/security/sodatsu-mitsumori-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sodatsu-mitsumori-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sodatsu-mitsumori.net/
coverage:
  checked: '2026-11-25'
  detail: Front page returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://sodatsu-mitsumori.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: 育つ見積は、過去の見積書を活かしてAIで見積書の明細を作成し、発注書・納品書・請求書の作成からPDF出力までを支援するサービスです。外部AIとのMCP連携にも対応しており、見積から請求書作成までのプロセスを効率化します。
image: https://sodatsu-mitsumori.net/assets/images/home-demo/estimate-ledger-og.jpg?v=efficient-quote
layout: provider
modified: '2026-11-24'
name: 育つ見積
nav: Providers
network: true
overview: '育つ見積 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Estimation, Invoicing, and Automation.


  育つ見積''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 41.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: unknown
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
  name: 育つ見積 Domain Security
  slug: sodatsu-mitsumori-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sodatsu-mitsumori-net
tags:
- Company
- Artificial Intelligence
- Estimation
- Invoicing
- Automation
- Japanese
website: https://sodatsu-mitsumori.net/
---
