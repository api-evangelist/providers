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
  type: Website
  url: https://ltse.com/
- group: company
  title: ''
  type: Blog
  url: https://ltse.com/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ltse.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ltse.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/ltse/security/ltse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ltse-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ltse/terms/ltse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ltse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ltse/eligibility/ltse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ltse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ltse/ai-preferences/ltse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ltse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ltse/data-license/ltse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ltse-data-license.yml
created: '2026-07-17'
description: The Long-Term Stock Exchange (LTSE) is a U.S. national securities exchange, approved by the SEC, built to help companies and investors focus on long-term value creation over short-term results. LTSE operates a stock exchange and trading platform with listing standards organized around five long-term principles covering stakeholders, strategy, executive compensation, board governance, and investor engagement. The company also publishes market and governance insights and produces The Eric Ries Show podcast. LTSE previously offered a cap-table management product (LTSE Equity, formerly Captable.io) which has since been sunset and transitioned to Astrella. LTSE exposes no public developer API, SDK, or developer portal; this profile captures its public web and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ltse.png
layout: provider
modified: '2026-07-20'
name: LTSE
nav: Providers
network: true
overview: 'LTSE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Exchange, Capital Markets, Financial Services, and Governance.


  LTSE''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ltse/ltse-2026-07-25T225632.png
security:
- kind: domain-security
  name: LTSE Domain Security
  slug: ltse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ltse
tags:
- Company
- Stock Exchange
- Capital Markets
- Financial Services
- Governance
- Long-Term Investing
- Trading
website: https://ltse.com/
---
