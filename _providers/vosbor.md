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
  href: https://artifacts.apis.io/vosbor/security/vosbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vosbor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vosbor.com/
- group: start
  title: ''
  type: Login
  url: https://www.exchange.vosbor.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.exchange.vosbor.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vosbor.com/privacy-policy/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.vosbor.com/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.vosbor.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.vosbor.com/careers/
- group: company
  title: ''
  type: Press
  url: https://www.vosbor.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vosbor
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/app/vosbor/id1571306210
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=exchange.vosbor.mobile
- group: agent
  href: https://artifacts.apis.io/vosbor/llms/vosbor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vosbor-llms.txt
- group: other
  href: https://artifacts.apis.io/vosbor/privacy/vosbor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vosbor-privacy-policy.yml
created: '2026-07-17'
description: Vosbor is a digital trading platform for bulk agricultural commodities, headquartered in Amsterdam with offices in Singapore and Shanghai. Founded in 2019 and backed by Lux Capital, its exchange lets trading firms and end users trade corn, wheat, soybean, palm oil and other grains and oilseeds in spot and forward markets, with integrated KYC, encrypted trade data, straight-through processing, and a WhatsApp AI broker that negotiates with multiple counterparties simultaneously. Market data is downloadable in CSV, and the company advertises data access through an API for customers, but publishes no public developer portal or API documentation.
image: https://www.vosbor.com/icons/icon-512x512.png
layout: provider
modified: '2026-07-21'
name: Vosbor
nav: Providers
network: true
overview: 'Vosbor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Commodities, Trading, and Agriculture.


  Vosbor''s developer surface includes signup flow, support, and 12 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.4
      facet: regulatory
      mean: 20.6
      score: 4.6
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vosbor/vosbor-2026-09-02T170508.png
security:
- kind: domain-security
  name: Vosbor Domain Security
  slug: vosbor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vosbor
tags:
- Company
- AgTech
- Commodities
- Trading
- Agriculture
- Exchange
- Marketplace
- Grain
- Oilseeds
website: https://www.vosbor.com/
---
