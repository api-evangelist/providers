---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.hamsa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hamsa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hamsa.com/docs/hamsa-privacy-overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hamsa.com/reference/api-documentation
- group: start
  title: ''
  type: Login
  url: https://developer.hamsa.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.hamsa.com/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hamsa.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hamsa.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hamsa-finance
- group: company
  title: ''
  type: Twitter
  url: https://x.com/hamsafinance
- group: agent
  href: https://artifacts.apis.io/hamsa/llms/hamsa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hamsa-llms.txt
- group: auth
  href: https://artifacts.apis.io/hamsa/authentication/hamsa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hamsa-authentication.yml
- group: design
  href: https://artifacts.apis.io/hamsa/conventions/hamsa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hamsa-conventions.yml
- group: design
  href: https://artifacts.apis.io/hamsa/conformance/hamsa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hamsa-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hamsa/security/hamsa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hamsa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hamsa/well-known/hamsa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hamsa-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/hamsa/terms/hamsa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hamsa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hamsa/privacy/hamsa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hamsa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hamsa/eligibility/hamsa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hamsa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hamsa/ai-preferences/hamsa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hamsa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hamsa/data-license/hamsa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hamsa-data-license.yml
created: '2026-07-17'
description: Hamsa (formerly HamsaPay) is a San Francisco-based financial infrastructure company "powering the Finternet." It builds the Hamsa Unified Confidential Ledger (UCL), a privacy-enabled, EVM-compatible, permissioned Layer-2 blockchain for banks and financial institutions, plus the Hamsa Privacy module that uses zero-knowledge-proof (ZKP) rollups on Hyperledger Besu to run confidential Delivery-versus-Payment (DvP) and Payment-versus-Payment (PvP) settlement, tokenized deposits, stablecoins, and CBDCs. The developer platform exposes an EVM-standard JSON-RPC API (eth_* methods) and DvP escrow smart contracts, authenticated with Ethereum message signatures and role-based access control. Hamsa has tokenized over $3.2B for Tier-1/Tier-2 banks (including Banco Safra's Safra Dolar stablecoin) and participates in the Brazilian Drex CBDC pilot.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hamsa.png
layout: provider
modified: '2026-07-19'
name: Hamsa
nav: Providers
network: true
overview: 'Hamsa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Blockchain, Payments, and Tokenization.


  Hamsa''s developer surface includes documentation, API reference, engineering blog, authentication, and 17 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 23.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hamsa/hamsa-2026-07-25T220608.png
security:
- kind: authentication
  name: Hamsa Authentication
  slug: hamsa-authentication
  summary_line: signature · 1 scheme
- kind: domain-security
  name: Hamsa Domain Security
  slug: hamsa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hamsa
tags:
- Company
- Financial Services
- Blockchain
- Payments
- Tokenization
- Privacy
- Zero-Knowledge Proofs
- CBDC
- Settlement
- DeFi
- EVM
- JSON-RPC
website: https://www.hamsa.com
---
