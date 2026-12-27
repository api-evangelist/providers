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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 14.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.moai.cash
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moai.cash/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moai.cash/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sloikaxyz
- group: start
  title: ''
  type: SignUp
  url: https://t.me/moaicash_bot
- group: operate
  title: ''
  type: Support
  url: https://t.me/moaicash_chat
- group: other
  title: ''
  type: X
  url: https://x.com/moaicash
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moaicash/
- group: auth
  href: https://artifacts.apis.io/moaicash/security/moaicash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moaicash-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/moaicash/well-known/moaicash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moaicash-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/moaicash/terms/moaicash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moaicash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moaicash/privacy/moaicash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moaicash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moaicash/eligibility/moaicash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moaicash-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.moai.cash/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://moai.cash/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Moai.cash is a Telegram-native cryptocurrency super app operated by Sloika Industries, Inc. that bundles digital-wallet, payments, and Web3 financial services into a familiar messaging interface. It advertises zero-fee transactions, support for 1,000+ tokens, multi-chain deposits, token swapping, peer-to-peer money transfers, prediction markets for real-world events, and an on-chain lottery (Megapot). The company promotes an embedded-apps "API" that lets third-party applications run inside the Moai experience (payment processing, wallet management, token operations, lending/borrowing, real-world assets, Web3 gaming, and tokenized stocks), but that API is gated behind an email access request with no public documentation, OpenAPI specification, base URL, or self-service developer portal at this time. Surfaced as a portfolio company of Point Nine and tracked in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moaicash.png
layout: provider
mcp_servers:
- description: Remote MCP server at moai.cash over HTTP; 6 tools listed.
  name: Moai.cash MCP Server
  slug: moaicash
modified: '2026-07-20'
name: Moai.cash
nav: Providers
network: true
overview: 'Moai.cash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Payments, Digital Wallet, and Web3.


  Moai.cash''s developer surface includes signup flow, support, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moaicash/moaicash-2026-08-07T183838.png
security:
- kind: domain-security
  name: Moai.cash Domain Security
  slug: moaicash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moaicash
tags:
- Company
- Cryptocurrency
- Payments
- Digital Wallet
- Web3
- Blockchain
- Fintech
- Prediction Markets
- Telegram
website: https://www.moai.cash
---
