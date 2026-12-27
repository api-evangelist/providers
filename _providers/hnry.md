---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The REST API behind the Hnry app. It backs the Hnry iOS/Android clients and the published Hnry Zapier integration, which exposes create/find operations over clients, invoices, invoice line items and e
  name: Hnry Platform API
  slug: hnry-platform-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://hnry.co.nz/
- group: commercial
  title: ''
  type: Pricing
  url: https://hnry.co.nz/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.hnry.io/signup/jurisdiction_selection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hnry.co.nz/agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hnry.co.nz/privacy/
- group: operate
  title: ''
  type: Support
  url: https://hnry.co.nz/product/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hnry.io/en/
- group: company
  title: ''
  type: Blog
  url: https://hnry.co.nz/resources/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HnryNZ
- group: auth
  href: https://artifacts.apis.io/hnry/security/hnry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hnry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hnry/conformance/hnry-conformance.yml
  title: ''
  type: Compliance
  url: conformance/hnry-conformance.yml
- group: design
  href: https://artifacts.apis.io/hnry/conformance/hnry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hnry-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hnry/security/hnry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hnry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hnry/security/hnry-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hnry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hnry/security/hnry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hnry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hnry/well-known/hnry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hnry-security.txt
- group: commercial
  href: https://artifacts.apis.io/hnry/plans/hnry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hnry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hnry/rate-limits/hnry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hnry-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/hnry/authentication/hnry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hnry-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hnry/llms/hnry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hnry-llms.txt
- group: build
  href: https://artifacts.apis.io/hnry/packages/hnry-packages.yml
  title: ''
  type: Packages
  url: packages/hnry-packages.yml
- group: design
  href: https://artifacts.apis.io/hnry/lifecycle/hnry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hnry-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/hnry/integrations/hnry-zapier.yml
  title: ''
  type: Integrations
  url: integrations/hnry-zapier.yml
- group: commercial
  href: https://artifacts.apis.io/hnry/terms/hnry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hnry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hnry/privacy/hnry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hnry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hnry/compliance/hnry-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hnry-compliance.yml
- group: other
  href: https://artifacts.apis.io/hnry/eligibility/hnry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hnry-eligibility.yml
created: '2026-08-22'
description: Hnry is a New Zealand-founded financial administration and accounting service for sole traders, contractors and freelancers, operating in New Zealand, Australia and the United Kingdom. Customers are issued a dedicated "Hnry Account" bank account; every payment that lands in it is automatically split — income tax, GST/VAT, ACC levies, Medicare levy and student loan repayments are calculated, deducted and paid to the revenue authority in real time, and the remainder is passed straight through to the customer. On top of that payment rail Hnry runs invoicing, invoice chasing, expense capture and review, allocations to savings/investments/charities, business reporting, tax filing and a Hnry Business Mastercard. Pricing is a single usage-based fee of 1% of each inbound payment plus tax, annually capped. The platform is a Rails application at app.hnry.io with a REST API that backs the mobile apps and a public Zapier integration; the API reference at app.hnry.io/api-docs and the "Developer
  Platform" workspace page are both credential-gated, so no machine-readable contract is published.
image: https://hnry.co.nz/img/social/opengraph.jpg
layout: provider
modified: '2026-08-22'
name: Hnry
nav: Providers
network: true
overview: 'Hnry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Tax, Payments, Invoicing, and Expense Management.


  Hnry''s developer surface includes pricing, signup flow, support, engineering blog, authentication, and 22 more developer resources.'
plans:
- name: Hnry Plans Pricing
  plan_count: 3
  slug: hnry-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Hnry Rate Limits
  slug: hnry-rate-limits
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 19.5
      score: 32.5
      weight: 0.15
    base: 32.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
    - europe
    - united-kingdom-ireland
  previous_composite: 34.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hnry/hnry-2026-09-02T145737.png
security:
- kind: authentication
  name: Hnry Authentication
  slug: hnry-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Hnry Domain Security
  slug: hnry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hnry Vulnerability Disclosure
  slug: hnry-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Hnry Trust Center
  slug: hnry-trust-center
  summary_line: ISO/IEC 27001
slug: hnry
tags:
- Accounting
- Tax
- Payments
- Invoicing
- Expense Management
- Financial Services
- Sole Traders
- Payroll
- Fintech
- New Zealand
- Australia
- United Kingdom
website: https://hnry.co.nz/
---
