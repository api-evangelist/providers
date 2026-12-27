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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://courtyard.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.courtyard.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.courtyard.io/courtyard/logistics-and-legal/user-agreements/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.courtyard.io/courtyard/logistics-and-legal/user-agreements/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/courtyard-io
- group: start
  title: ''
  type: SignUp
  url: https://courtyard.io/
- group: agent
  href: https://artifacts.apis.io/courtyard/llms/courtyard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/courtyard-llms.txt
- group: agent
  href: https://artifacts.apis.io/courtyard/well-known/courtyard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/courtyard-well-known.yml
- group: auth
  href: https://artifacts.apis.io/courtyard/well-known/courtyard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/courtyard-security.txt
- group: auth
  href: https://artifacts.apis.io/courtyard/well-known/courtyard-security.txt
  title: ''
  type: Security
  url: well-known/courtyard-security.txt
- group: auth
  href: https://artifacts.apis.io/courtyard/security/courtyard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/courtyard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/courtyard/security/courtyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courtyard-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/courtyard/terms/courtyard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/courtyard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/courtyard/privacy/courtyard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/courtyard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/courtyard/eligibility/courtyard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/courtyard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/courtyard/ai-preferences/courtyard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/courtyard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/courtyard/data-license/courtyard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/courtyard-data-license.yml
created: '2026-07-17'
description: Courtyard (courtyard.io) is a marketplace and tokenization service for physical collectibles — trading cards, luxury watches, and other graded assets. Collectors vault a physical item in Courtyard's insured facility and receive a blockchain-backed digital token (an NFT on Ethereum/Polygon) representing verified ownership, which can then be instantly bought, sold, bid on, or redeemed for physical shipment. The platform combines a "Proof of Integrity" authentication process, KYC-gated onboarding, a hosted wallet with fiat funding, digital pack drops and auctions, and a curated showroom experience. Courtyard is a Forerunner Ventures portfolio company operating in the commerce / collectibles sector; it exposes a consumer web application and smart contracts rather than a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/courtyard.png
layout: provider
modified: '2026-07-18'
name: Courtyard
nav: Providers
network: true
overview: 'Courtyard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Collectibles, Marketplace, and Tokenization.


  Courtyard''s developer surface includes documentation, support, signup flow, and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 18.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/courtyard/courtyard-2026-07-25T210528.png
security:
- kind: domain-security
  name: Courtyard Domain Security
  slug: courtyard-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Courtyard Vulnerability Disclosure
  slug: courtyard-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: courtyard
tags:
- Company
- Commerce
- Collectibles
- Marketplace
- Tokenization
- NFT
- Blockchain
- Web3
website: https://courtyard.io
---
