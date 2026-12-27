---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.xpeng.com
- group: company
  title: ''
  type: Blog
  url: https://www.xpeng.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.xpeng.com/service
- group: operate
  title: ''
  type: Community
  url: https://bbs.xiaopeng.com/
- group: start
  title: ''
  type: Login
  url: https://login.xpeng.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xpeng.com/policy
- group: auth
  href: https://artifacts.apis.io/xpeng/security/xpeng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xpeng-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xpeng/security/xpeng-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xpeng-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.xiaopeng.com/
- group: build
  href: https://artifacts.apis.io/xpeng/packages/xpeng-packages.yml
  title: ''
  type: Packages
  url: packages/xpeng-packages.yml
- group: agent
  href: https://artifacts.apis.io/xpeng/llms/xpeng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xpeng-llms.txt
- group: other
  href: https://artifacts.apis.io/xpeng/privacy/xpeng-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xpeng-privacy-policy.yml
created: '2026-07-17'
description: 'XPENG (Xiaopeng Motors) is a Chinese smart electric-vehicle company headquartered in Guangzhou that designs and manufactures smart EVs (G6, G7, G9, P7/P7+, X9, MONA M03) with in-house advanced driver-assistance and in-car software, listed on the NYSE (XPEV) and HKEX (9868). Surfaced as a portfolio company of HSG and idg-capital. XPENG publishes no public developer API: its open platform (open.xiaopeng.com) is geo-restricted and account-gated, and no public API docs, specs, or SDKs were found.'
image: https://a-cdn.xpeng.com/mall/public/favicon.svg
layout: provider
modified: '2026-07-21'
name: Xpeng
nav: Providers
network: true
overview: 'Xpeng is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Automotive, Electric Vehicles, and Smart Mobility.


  Xpeng''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xpeng/xpeng-2026-09-02T171144.png
security:
- kind: domain-security
  name: Xpeng Domain Security
  slug: xpeng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xpeng Vulnerability Disclosure
  slug: xpeng-vulnerability-disclosure
  summary_line: Hackerone
slug: xpeng
tags:
- Company
- Technology
- Automotive
- Electric Vehicles
- Smart Mobility
- Autonomous Driving
- China
website: https://www.xpeng.com
---
