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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://getcogni.com/
- group: company
  title: ''
  type: Blog
  url: https://getcogni.com/blog
- group: operate
  title: ''
  type: Support
  url: https://cognihelp.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcogni.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcogni.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/cogni/security/cogni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cogni-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cogni/terms/cogni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cogni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cogni/privacy/cogni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cogni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cogni/eligibility/cogni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cogni-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cogni/ai-preferences/cogni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cogni-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cogni/data-license/cogni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cogni-data-license.yml
created: '2026-07-17'
description: Cogni is a non-custodial cryptocurrency wallet and digital-asset management app that consolidates cash, crypto, and NFTs in a single mobile experience. Users hold their own private keys, back up their seed phrase to iCloud, manage assets across multiple blockchains and Layer 2 networks, store and view NFTs, and connect to web3 dApps directly from the app. Backed by Techstars, Cogni is a consumer-facing mobile product and publishes no public developer API, SDK, or OpenAPI at this time; this profile captures its public web properties and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cogni.png
layout: provider
modified: '2026-07-18'
name: Cogni
nav: Providers
network: true
overview: 'Cogni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, Web3, and Blockchain.


  Cogni''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cogni/cogni-2026-07-25T205959.png
security:
- kind: domain-security
  name: Cogni Domain Security
  slug: cogni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cogni
tags:
- Company
- Cryptocurrency
- Wallets
- Web3
- Blockchain
- NFT
- Self-Custody
- Fintech
- Digital Assets
- DApps
website: https://getcogni.com/
---
