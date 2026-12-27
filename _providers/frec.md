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
- group: auth
  href: https://artifacts.apis.io/frec/security/frec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frec.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://frec.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://frec.com/resources
- group: operate
  title: ''
  type: Support
  url: https://help.frec.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frec.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frec.com/privacy
- group: company
  title: ''
  type: About
  url: https://frec.com/about
created: '2026-07-17'
description: Frec is a San Francisco fintech offering tax-aware, automated direct indexing for retail investors. Its products — Classic Direct Indexing, Long Short Direct Indexing, Diversify, Trade, Treasury cash management, and a Portfolio Line of Credit — replicate market indices with individual stocks while running automated tax-loss harvesting to minimize capital gains taxes at fees starting around 0.09%. Frec is an SEC-registered investment adviser and SIPC member managing over $1.25B in assets, founded by Mo Al Adham and backed by Greylock. The company ships a consumer investing app and website but does not currently expose a public developer API, so this profile is identity- and security-posture-only.
image: https://frec.com/webstatic/svg/logo.svg
layout: provider
modified: '2026-07-19'
name: Frec
nav: Providers
network: true
overview: 'Frec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Wealth Management, and Direct Indexing.


  Frec''s developer surface includes pricing, engineering blog, support, and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.25
      facet: regulatory
      mean: 20.6
      score: 12.3
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frec/frec-2026-07-25T215124.png
security:
- kind: domain-security
  name: Frec Domain Security
  slug: frec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: frec
tags:
- Company
- Fintech
- Investing
- Wealth Management
- Direct Indexing
- Tax Optimization
- Brokerage
website: https://frec.com/
---
