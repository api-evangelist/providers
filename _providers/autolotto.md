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
- group: company
  title: ''
  type: Blog
  url: https://lottery.com/blog/
- group: auth
  href: https://artifacts.apis.io/autolotto/security/autolotto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autolotto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lottery.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lottery.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lottery.com/privacy
- group: commercial
  href: https://artifacts.apis.io/autolotto/terms/autolotto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autolotto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autolotto/privacy/autolotto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autolotto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autolotto/eligibility/autolotto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autolotto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/autolotto/data-license/autolotto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autolotto-data-license.yml
created: '2026-07-17'
description: AutoLotto, Inc. operates Lottery.com, a mobile platform that lets users in participating US states play official draw lottery games such as Powerball and Mega Millions from their phones, track tickets, view winning numbers, jackpot sizes and draw times, and collect winnings to a linked bank account. Beyond the consumer app, AutoLotto runs a business data-licensing offering that syndicates results and draw data for hundreds of lottery games worldwide to partner digital properties. AutoLotto is venture-backed (500 Global, Pantera Capital) and its parent trades publicly. As of this enrichment pass Lottery.com exposes no public developer API, OpenAPI specification, SDKs, or self-service developer portal; data access is arranged through a manual "license our data" inquiry form rather than a programmatic surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autolotto.png
layout: provider
modified: '2026-10-06'
name: AutoLotto
nav: Providers
network: true
overview: 'AutoLotto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lottery, Gaming, Consumer, and Mobile.


  AutoLotto''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autolotto/autolotto-2026-07-25T201825.png
security:
- kind: domain-security
  name: AutoLotto Domain Security
  slug: autolotto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autolotto
tags:
- Company
- Lottery
- Gaming
- Consumer
- Mobile
- Data Licensing
- Entertainment
website: https://lottery.com
---
