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
api_count: 1
apis:
- description: 'The Faraway Platform API surfaces the developer platform behind Faraway''s interoperable gaming ecosystem. Its API reference (login-gated) and llms.txt index are published at docs.faraway.com; the API '
  name: Faraway Platform API
  slug: faraway-platform-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/faraway/security/faraway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faraway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faraway.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.faraway.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.faraway.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.faraway.com/reference
- group: start
  title: ''
  type: SignUp
  url: https://id.faraway.com/
- group: start
  title: ''
  type: Login
  url: https://id.faraway.com/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/faraway
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faraway.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faraway.com/privacy
- group: agent
  href: https://artifacts.apis.io/faraway/llms/faraway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faraway-llms.txt
- group: commercial
  href: https://artifacts.apis.io/faraway/terms/faraway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/faraway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/faraway/privacy/faraway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/faraway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/faraway/eligibility/faraway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/faraway-eligibility.yml
created: '2026-07-17'
description: Faraway is a web3 gaming company building an interoperable gaming ecosystem for players, creators, and studios. Its platform lets game studios integrate player-driven, blockchain-based economies into their titles across EVM-compatible chains and Solana, with a unified player identity and wallet (id.faraway.com), a creator platform for user-generated content and monetization (create.faraway.com), and an in-game marketplace and secondary-trading shop (shop.faraway.com). Faraway publishes a developer platform with an API reference and an llms.txt index at docs.faraway.com. The company is backed by a16z, Lightspeed Venture Partners, and Pantera Capital.
image: https://faraway.com/unfurl.jpg
layout: provider
modified: '2026-07-19'
name: Faraway
nav: Providers
network: true
overview: 'Faraway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Web3, Blockchain, and Gaming Economy.


  Faraway''s developer surface includes documentation, API reference, signup flow, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/faraway/faraway-2026-07-25T214245.png
security:
- kind: domain-security
  name: Faraway Domain Security
  slug: faraway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: faraway
tags:
- Company
- Gaming
- Web3
- Blockchain
- Gaming Economy
- Player Identity
- Marketplace
- Creator Platform
- NFT
- Developer Platform
website: https://faraway.com/
---
