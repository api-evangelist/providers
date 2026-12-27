---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://invoice2go.com'', ''status'': 301, ''note'': ''declared website redirects to https://invoice.2go.com:443/ — a different registrable domain (invoice2go.com -> 2go.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: BILL
  type: ParentCompany
  url: https://apis.io/providers/bill/
- group: company
  title: ''
  type: Website
  url: https://invoice2go.com
- group: commercial
  title: ''
  type: Pricing
  url: https://invoice2go.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://invoice2go.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://account.2go.com
- group: operate
  title: ''
  type: Support
  url: https://support.2go.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://invoice2go.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoice2go.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoice2go.com/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invoice2go
- group: build
  title: ''
  type: Integrations
  url: https://integrations.invoice2go.com/
- group: auth
  title: ''
  type: Security
  url: https://invoice2go.com/security/
- group: auth
  href: https://artifacts.apis.io/invoice2go/security/invoice2go-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invoice2go-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invoice2go/security/invoice2go-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoice2go-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/invoice2go/llms/invoice2go-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoice2go-llms.txt
- group: commercial
  href: https://artifacts.apis.io/invoice2go/terms/invoice2go-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invoice2go-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invoice2go/privacy/invoice2go-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invoice2go-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invoice2go/eligibility/invoice2go-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invoice2go-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/invoice2go/ai-preferences/invoice2go-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/invoice2go-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/invoice2go/data-license/invoice2go-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/invoice2go-data-license.yml
created: '2026-07-17'
description: Invoice2go (part of BILL) is a mobile-first invoicing and small-business management platform for freelancers, contractors, and self-employed professionals. It lets users create and send professional invoices and estimates, accept online payments via bank transfer, credit and debit card, and PayPal, track expenses and billable time, capture customer reviews, and view business reports across web, iOS, and Android. Serving roughly 225,000 small-business users, Invoice2go focuses on getting paid faster and simplifying back-office admin. It was acquired by BILL in 2021. There is no live public developer API; third-party integrations are delivered through an Apideck-powered integrations marketplace (QuickBooks, Xero, MYOB, HubSpot, Shopify, Zapier, and more).
image: https://invoice2go.imgix.net/2021/06/Invoice2go-Logo-@3x.png
layout: provider
modified: '2026-07-19'
name: Invoice2go
nav: Providers
network: true
overview: 'Invoice2go is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Invoicing, Payments, and Small Business.


  Invoice2go''s developer surface includes pricing, signup flow, support, engineering blog, and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invoice2go/invoice2go-2026-07-25T222759.png
security:
- kind: domain-security
  name: Invoice2go Domain Security
  slug: invoice2go-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Invoice2go Vulnerability Disclosure
  slug: invoice2go-vulnerability-disclosure
  summary_line: Hackerone
slug: invoice2go
tags:
- Company
- Fintech
- Invoicing
- Payments
- Small Business
- Accounting
- Estimates
- Expense Management
website: https://invoice2go.com
---
