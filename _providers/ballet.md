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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://store.ballet.com/blogs/ballet-blogs
- group: company
  title: ''
  type: BlogRSS
  url: https://store.ballet.com/blogs/ballet-blogs.atom
- group: auth
  href: https://artifacts.apis.io/ballet/security/ballet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ballet.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/balletcrypto
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@BalletCrypto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ballet.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ballet.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/ballet/terms/ballet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ballet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ballet/privacy/ballet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ballet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ballet/eligibility/ballet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ballet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ballet/ai-preferences/ballet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ballet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ballet/data-license/ballet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ballet-data-license.yml
created: '2026-07-17'
description: Ballet is a consumer cryptocurrency cold-storage company founded by Bobby Lee that makes physical, non-electronic wallet cards based on the BIP38 open-source standard, letting people store Bitcoin, Ethereum, XRP and 1,000+ coins and NFTs safe from electronic hacking and preventable user error. The physical REAL Series card holds the keys; a companion mobile app, Ballet Crypto, lets holders check balances and market value and add assets. Backed by Ribbit Capital, Ballet is a hardware/consumer product rather than a developer platform, so it publishes no public API — this profile captures its identity, security posture, and open-source footprint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ballet.png
layout: provider
modified: '2026-10-06'
name: Ballet
nav: Providers
network: true
overview: 'Ballet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Wallets, Cold Storage, and Bitcoin.


  Ballet''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 9.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ballet/ballet-2026-07-25T202312.png
security:
- kind: domain-security
  name: Ballet Domain Security
  slug: ballet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ballet
tags:
- Company
- Cryptocurrency
- Wallets
- Cold Storage
- Bitcoin
- Hardware Wallet
- Self-Custody
website: https://www.ballet.com
---
