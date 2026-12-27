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
  url: https://www.fin.tech/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fin.tech/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fin.tech/privacy
- group: agent
  href: https://artifacts.apis.io/fin-tech/llms/fin-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fin-tech-llms.txt
- group: auth
  href: https://artifacts.apis.io/fin-tech/security/fin-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fin-tech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fin-tech/terms/fin-tech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fin-tech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fin-tech/privacy/fin-tech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fin-tech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fin-tech/eligibility/fin-tech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fin-tech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fin-tech/ai-preferences/fin-tech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fin-tech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fin-tech/data-license/fin-tech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fin-tech-data-license.yml
created: '2026-07-17'
description: 'Fin (fin.tech) is a crypto-native payments company that lets users and businesses move millions of dollars instantly — to other Fin users, directly into bank accounts, or across crypto rails. It provides business-grade payment rails that feel like a consumer payment app rather than crypto: instant global settlement in seconds, native support to deposit and withdraw to bank accounts, and send/receive of USDT, USDC, ETH, and BTC, while Fin abstracts the underlying crypto settlement behind a clean fintech interface. Backed by Sequoia, Multicoin, and Pantera Capital, Fin operates a private, auth-gated production API surface (api.fin.tech) and publishes an llms.txt for agents; it does not currently publish a public developer portal, OpenAPI, or SDKs. Surfaced in the API Evangelist network as a Pantera Capital portfolio company (sector: crypto) and enriched from its public web surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fintech.png
layout: provider
modified: '2026-07-19'
name: Fin
nav: Providers
network: true
overview: Fin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Payments, Stablecoins, and Banking.
random_paper: 22
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fin-tech/fin-tech-2026-07-25T214549.png
security:
- kind: domain-security
  name: Fin Domain Security
  slug: fin-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fin-tech
tags:
- Company
- Cryptocurrency
- Payments
- Stablecoins
- Banking
- Cross-Border Payments
- Settlement
- Fintech
website: https://www.fin.tech/
---
