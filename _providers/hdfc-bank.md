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
api_count: 1
apis:
- description: HDFC Bank’s APIs enable open banking integration for partners, providing account information, transaction history, and fund transfers.
  name: HDFC Bank API
  slug: hdfc-bank-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hdfc-bank/authentication/hdfc-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hdfc-bank-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hdfc-bank/llms/hdfc-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hdfc-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/hdfc-bank/hosts/hdfc-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hdfc-bank-hosts.yml
- group: other
  href: https://artifacts.apis.io/hdfc-bank/vendors/hdfc-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hdfc-bank-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hdfc.bank.in/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://merchantmandate.hdfc.bank.in/login
- group: auth
  href: https://artifacts.apis.io/hdfc-bank/security/hdfc-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hdfc-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hdfc.bank.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hdfc.bank.in/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hdfc.bank.in/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hdfc.bank.in/api-catalog
- group: operate
  title: ''
  type: Support
  url: https://developer.hdfc.bank.in/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HDFC-Bank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hdfc.bank.in/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/hdfc-bank/terms/hdfc-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hdfc-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hdfc-bank/privacy/hdfc-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hdfc-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hdfc-bank/eligibility/hdfc-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hdfc-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hdfc-bank/ai-preferences/hdfc-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hdfc-bank-ai-preferences.yml
coverage:
  checked: '2026-10-28'
  detail: The developer portal provides human‑readable API documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable specification.
  evidence:
  - status: 200
    url: https://developer.hdfc.bank.in/api-catalog
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: HDFC Bank Ltd. is one of India’s leading private sector banks, offering a wide range of financial services including retail banking, corporate banking, loans, credit cards, and digital payments. The bank provides an open banking developer portal that publishes APIs for account information, transaction history, fund transfers, and other services to enable fintech integration. The portal is hosted at https://developer.hdfc.bank.in/ and requires registration for full access.
image: https://www.hdfc.bank.in/content/dam/hdfcbankpws/home-page/hdfc-bank-logo.svg
layout: provider
modified: '2026-10-28'
name: HDFC Bank
nav: Providers
network: true
overview: 'HDFC Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Finance, India, Payments, and Open Banking.


  HDFC Bank''s developer surface includes authentication, documentation, API reference, support, and 14 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 20.4
      score: 12.3
      weight: 0.15
    base: 23.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hdfc-bank/hdfc-bank-2026-11-03T133257.png
security:
- kind: authentication
  name: HDFC Bank Authentication
  slug: hdfc-bank-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: HDFC Bank Domain Security
  slug: hdfc-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hdfc-bank
tags:
- Banking
- Finance
- India
- Payments
- Open Banking
website: https://hdfc.bank.in/
---
