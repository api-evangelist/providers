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
  url: https://meanwhile.bm/press/
- group: company
  title: ''
  type: Website
  url: https://meanwhile.bm/
- group: start
  title: ''
  type: Login
  url: https://application.meanwhile.bm/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meanwhile.bm/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meanwhile.bm/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@meanwhile.bm
- group: auth
  href: https://artifacts.apis.io/meanwhile/security/meanwhile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meanwhile-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/meanwhile/terms/meanwhile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meanwhile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meanwhile/privacy/meanwhile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meanwhile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meanwhile/eligibility/meanwhile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meanwhile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meanwhile/ai-preferences/meanwhile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meanwhile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meanwhile/data-license/meanwhile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meanwhile-data-license.yml
created: '2026-07-17'
description: Meanwhile is the first BMA-licensed innovative life insurer in Bermuda, offering whole life insurance policies denominated entirely in Bitcoin rather than fiat. Its BTC Life product lets customers pay premiums in Bitcoin that grow at a guaranteed rate in Bitcoin terms, borrow tax-free against up to 90% of policy value after one year, and pass a full day-one death benefit to beneficiaries without managing wallets or seed phrases. The company is backed by Pantera, Bain Capital Crypto, Sam Altman, Northwestern Mutual, and Framework Ventures, and raised $82M in October 2025. Meanwhile publishes no public developer API, portal, or SDKs; this profile captures its identity, public web properties, and probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meanwhile.png
layout: provider
modified: '2026-10-06'
name: Meanwhile
nav: Providers
network: true
overview: 'Meanwhile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Bitcoin, Insurance, and Life Insurance.


  Meanwhile''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meanwhile/meanwhile-2026-08-07T172301.png
security:
- kind: domain-security
  name: Meanwhile Domain Security
  slug: meanwhile-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meanwhile
tags:
- Company
- Cryptocurrency
- Bitcoin
- Insurance
- Life Insurance
- Fintech
- Bermuda
website: https://meanwhile.bm/
---
