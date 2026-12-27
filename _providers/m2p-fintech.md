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
  url: https://m2pfintech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.m2pfintech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.m2pfintech.com/
- group: company
  title: ''
  type: Blog
  url: https://m2pfintech.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://m2pfintech.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://m2pfintech.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://m2pfintech.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/m2p-fintech/llms/m2p-fintech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m2p-fintech-llms.txt
- group: auth
  href: https://artifacts.apis.io/m2p-fintech/security/m2p-fintech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m2p-fintech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/m2p-fintech/terms/m2p-fintech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/m2p-fintech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/m2p-fintech/privacy/m2p-fintech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/m2p-fintech-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/m2p-fintech/ai-preferences/m2p-fintech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/m2p-fintech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/m2p-fintech/data-license/m2p-fintech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/m2p-fintech-data-license.yml
created: '2026-07-17'
description: M2P Fintech is Asia's largest API infrastructure company, powering banking, lending, and payment solutions for fintechs, banks, NBFCs, and enterprises. Founded in 2014 and headquartered in Chennai, India, M2P operates across 30+ countries and processes 20+ billion transactions for 50+ million end customers. Its modular, cloud-native, API-first product suite lets businesses embed financial services — core banking (Turing CBS), card issuance (credit, debit, prepaid, forex), UPI, cross-border payments, loan origination and management (Finflux), merchant management, BNPL, microfinance, KYC (Syntizen), reconciliation (Recon360), fraud and AML monitoring, 3DS access control, and neobanking — with up to 5X faster go-to-market.
image: https://m2pfintech.com/Assets/m2p-og-logo.png
layout: provider
modified: '2026-07-20'
name: M2P Fintech
nav: Providers
network: true
overview: 'M2P Fintech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Lending, and Payments.


  M2P Fintech''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/m2p-fintech/m2p-fintech-2026-07-25T225813.png
security:
- kind: domain-security
  name: M2P Fintech Domain Security
  slug: m2p-fintech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: m2p-fintech
tags:
- Company
- Fintech
- Banking
- Lending
- Payments
- Banking as a Service
- Card Issuing
- UPI
- KYC
- Cross-Border Payments
- Financial Infrastructure
website: https://m2pfintech.com/
---
