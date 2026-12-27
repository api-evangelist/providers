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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://getapron.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getapron.com/accountants
- group: commercial
  title: ''
  type: Pricing
  url: https://getapron.com/pricing/owners
- group: start
  title: ''
  type: SignUp
  url: https://app.getapron.com/auth
- group: start
  title: ''
  type: Login
  url: https://app.getapron.com/auth
- group: operate
  title: ''
  type: Support
  url: https://support.getapron.com/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.getapron.com/en
- group: company
  title: ''
  type: Blog
  url: https://blog.getapron.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getapron.com/terms-and-policies/apron-payments
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getapron.com/terms-and-policies/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://getapron.com/security
- group: agent
  href: https://artifacts.apis.io/apron/llms/apron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apron-llms.txt
- group: auth
  href: https://artifacts.apis.io/apron/security/apron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apron-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/apron/terms/apron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apron/privacy/apron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apron/compliance/apron-compliance.yml
  title: ''
  type: Attestations
  url: compliance/apron-compliance.yml
- group: other
  href: https://artifacts.apis.io/apron/eligibility/apron-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apron-eligibility.yml
created: '2026-07-17'
description: Apron is a London, UK-based financial technology company that helps small business owners, accountants, and bookkeepers automate supplier payments, payroll, expenses, and payment collection. The platform captures invoices, batches and pays bills directly from a business bank account, and reconciles transactions in real time with accounting software such as Xero and QuickBooks Online. Founded by Bogdan Uzbekov (an early Revolut operator), Apron serves more than 10,000 businesses and is an FCA-authorised Electronic Money Institution (firm reference 1004915), ISO 27001 certified, and regulated under the UK Payment Services Regulations 2017 and Electronic Money Regulations 2011. Apron does not currently publish a public developer API; it integrates as a consumer of the Xero and QuickBooks accounting APIs.
image: https://getapron.com/og-image.jpg
layout: provider
modified: '2026-07-18'
name: Apron
nav: Providers
network: true
overview: 'Apron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Accounts Payable, and Bill Pay.


  Apron''s developer surface includes pricing, signup flow, support, engineering blog, and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apron/apron-2026-07-25T200909.png
security:
- kind: domain-security
  name: Apron Domain Security
  slug: apron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apron
tags:
- Company
- Fintech
- Payments
- Accounts Payable
- Bill Pay
- Accounting
- Payroll
- Expenses
- Small Business
- Reconciliation
website: https://getapron.com/
---
