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
- group: auth
  href: https://artifacts.apis.io/leapmotor/security/leapmotor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapmotor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leapmotor.net/
- group: company
  title: Leapmotor China
  type: Website
  url: https://www.leapmotor.cn/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.leapmotor.com/en/
- group: operate
  title: Help & Support
  type: Support
  url: https://www.leapmotor.net/uk/assistance
- group: operate
  title: Customer Assistance Centre
  type: HelpCenter
  url: https://www.leapmotor.net/uk/customerassistancecentre
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leapmotor.net/uk/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leapmotor.net/uk/terms-conditions
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.leapmotor.net/uk/cookie-policy
- group: build
  href: https://artifacts.apis.io/leapmotor/packages/leapmotor-packages.yml
  title: Leapmotor community packages
  type: Packages
  url: packages/leapmotor-packages.yml
- group: agent
  href: https://artifacts.apis.io/leapmotor/well-known/leapmotor-well-known.yml
  title: Well-known discovery probe
  type: WellKnown
  url: well-known/leapmotor-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leapmotor/llms/leapmotor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leapmotor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/leapmotor/terms/leapmotor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leapmotor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leapmotor/eligibility/leapmotor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leapmotor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/leapmotor/data-license/leapmotor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leapmotor-data-license.yml
created: '2026-07-17'
description: 'Leapmotor (Zhejiang Leapmotor Technology Co., Ltd., HKEX: 9863) is a Chinese intelligent electric vehicle manufacturer founded in 2015 and headquartered in Hangzhou, China, which sold its first vehicles in 2019. Leapmotor designs and builds battery-electric and range-extended (REEV) passenger vehicles — including the T03 city car and the B03X, B05, B10 and C10 SUVs — on its own vertically integrated LEAP platform, developing its electric drive, battery, and intelligent cockpit and driving systems in house. Stellantis took a stake in the company in 2023 and, through the Leapmotor International joint venture, distributes Leapmotor vehicles across Europe and other export markets via leapmotor.net. Leapmotor operates connected-vehicle services — the Leapmotor mobile app, OTA software updates, and the Leapmotor Connected Experience — but publishes no public developer API program, developer portal, or API documentation; the vehicle cloud interfaces used by its mobile app are private
  and only reached through unofficial, reverse-engineered community clients.'
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/company/leapmotor.png
layout: provider
modified: '2026-07-19'
name: Leapmotor
nav: Providers
network: true
overview: 'Leapmotor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Automotive, Electric Vehicles, and Connected Vehicles.


  Leapmotor''s developer surface includes support and 14 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leapmotor/leapmotor-2026-08-07T171530.png
security:
- kind: domain-security
  name: Leapmotor Domain Security
  slug: leapmotor-domain-security
  summary_line: TLSv1.3
slug: leapmotor
tags:
- Company
- Technology
- Automotive
- Electric Vehicles
- Connected Vehicles
- Manufacturing
- Mobility
- China
website: https://www.leapmotor.net/
---
