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
  href: https://artifacts.apis.io/pocket-protector/security/pocket-protector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocket-protector-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pocketprotector.xyz/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pocketprotector.xyz/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pocketprotector.xyz/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/pocket-protector/terms/pocket-protector-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pocket-protector-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pocket-protector/privacy/pocket-protector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pocket-protector-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pocket-protector/eligibility/pocket-protector-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pocket-protector-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pocket-protector/ai-preferences/pocket-protector-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pocket-protector-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pocket-protector/data-license/pocket-protector-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pocket-protector-data-license.yml
created: '2026-07-17'
description: Pocket Protector is a consumer peer-to-peer trading application operated by Pocket Protector Inc. Under the tagline "Trade Better Together," it lets users trade items and assets with one another through an iOS app and an accompanying Telegram bot (@pocketprotectorbot). The company was surfaced as a portfolio company of Electric Capital and added to the API Evangelist network for enrichment; as of this pass it publishes a marketing site with privacy and terms pages but no public developer API, SDK, documentation, or OpenAPI surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pocket-protector.png
layout: provider
modified: '2026-07-20'
name: Pocket Protector
nav: Providers
network: true
overview: Pocket Protector is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Consumer App, Mobile, and iOS.
random_paper: 5
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 20.6
      score: 13.3
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pocket-protector/pocket-protector-2026-09-02T151845.png
security:
- kind: domain-security
  name: Pocket Protector Domain Security
  slug: pocket-protector-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pocket-protector
tags:
- Company
- Trading
- Consumer App
- Mobile
- iOS
- Telegram
- Peer-to-Peer
website: https://www.pocketprotector.xyz/
---
