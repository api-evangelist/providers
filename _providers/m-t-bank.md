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
api_count: 10
apis:
- description: Institutional payment initiation product listed in M&T's Banking and Treasury API group on the developer portal. Per-product reference is available after Entra login and Azure APIM subscription.
  name: Payment Initiation API
  slug: payment-initiation
- description: Payment status lookup product in the Banking and Treasury API group. Reference gated behind portal authentication.
  name: Payment Status API
  slug: payment-status
- description: Cash activity reporting product in the Banking and Treasury API group for treasury-management clients. Reference gated behind portal authentication.
  name: Cash Activity API
  slug: cash-activity
- description: Cash projection / forecasting product in the Banking and Treasury API group. Reference gated behind portal authentication.
  name: Cash Projection API
  slug: cash-projection
- description: Pending transactions reporting product in the Banking and Treasury API group. Reference gated behind portal authentication.
  name: Pending Transactions API
  slug: pending-transactions
- description: Event notification setup and subscription product enabling callback/webhook delivery with request signing, listed in the Banking and Treasury API group. Reference gated behind portal authentication.
  name: Event Notification API
  slug: event-notification
- description: Wilmington Trust custody end-of-day product for institutional clients, listed in the portal's Custody API group. Reference gated behind portal authentication.
  name: Custody End of Day API
  slug: custody-end-of-day
- description: Fund valuation and accounting product (transfer-agency / fund-administration services) in the Custody API group. Reference gated behind portal authentication.
  name: Fund Accounting API
  slug: fund-accounting
- description: Account valuations product supporting custody and institutional portfolio reporting. Reference gated behind portal authentication.
  name: Account Valuations API
  slug: account-valuations
- description: Position exposure product for institutional custody/portfolio clients. Reference gated behind portal authentication.
  name: Position Exposure API
  slug: position-exposure
artifact_total: 11
common:
- group: start
  title: ''
  type: Login
  url: https://www.mtb.com/login
- group: auth
  href: https://artifacts.apis.io/m-t-bank/security/m-t-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m-t-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mtb.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mtb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mtb.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mtb.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developer.mtb.com/support
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/m&t-bank
- group: company
  title: ''
  type: Blog
  url: https://newsroom.mtb.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mtb.com/help-center/bank-policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mtb.com/privacy
- group: other
  title: ''
  type: TreasuryManagement
  url: https://www.mtb.com/commercial/treasury-management
- group: auth
  href: https://artifacts.apis.io/m-t-bank/security/m-t-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m-t-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/m-t-bank/llms/m-t-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m-t-bank-llms.txt
- group: commercial
  href: https://artifacts.apis.io/m-t-bank/terms/m-t-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/m-t-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/m-t-bank/privacy/m-t-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/m-t-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/m-t-bank/eligibility/m-t-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/m-t-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/m-t-bank/ai-preferences/m-t-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/m-t-bank-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/m-t-bank/data-license/m-t-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/m-t-bank-data-license.yml
created: '2026-07-23'
description: 'M&T Bank is a US super-regional bank holding company (M&T Bank Corporation, NYSE: MTB) headquartered in Buffalo, New York, operating through its national bank subsidiary Manufacturers and Traders Trust Company. With roughly $200 billion in assets it is one of the twenty largest US commercial banks, serving consumers, businesses, and institutional clients across the eastern United States, and it owns Wilmington Trust, its custody, fund-administration, and wealth arm. Unlike UK/AU open banking there is no single mandated contract in the US, so M&T''s public API posture is split: it runs a real first-party Developer Portal / "API Store" at developer.mtb.com for institutional and wholesale clients (Banking & Treasury plus Wilmington Trust Custody APIs), gated behind Microsoft Entra login and Azure API Management subscription keys with per-product OpenAPI reference available only after authentication. Consumer-permissioned account data is shared through aggregators (Plaid) rather
  than a public first-party consumer API. No public FDX conformance or CFPB Section 1033 data-access API is documented on the portal at review time.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: M&T Bank
nav: Providers
network: true
overview: 'M&T Bank is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Super-Regional Bank, and Treasury Management.


  M&T Bank''s developer surface includes documentation, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 15.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/m-t-bank/m-t-bank-2026-07-25T225807.png
security:
- kind: domain-security
  name: M&T Bank Domain Security
  slug: m-t-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: m-t-bank
tags:
- Financial Services
- Banking
- United States
- Super-Regional Bank
- Treasury Management
- Payments
- Custody
- Fund Accounting
- Open Finance
website: https://www.mtb.com/
---
