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
- group: auth
  href: https://artifacts.apis.io/headnote/security/headnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headnote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://headnote.com/
- group: company
  title: ''
  type: About
  url: https://headnote.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://headnote.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.headnote.com/
- group: operate
  title: ''
  type: Support
  url: https://headnote.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://headnote.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://headnote.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://headnote.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://headnote.com/security-and-compliance/
- group: commercial
  href: https://artifacts.apis.io/headnote/terms/headnote-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/headnote-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/headnote/privacy/headnote-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/headnote-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/headnote/compliance/headnote-compliance.yml
  title: ''
  type: Attestations
  url: compliance/headnote-compliance.yml
- group: other
  href: https://artifacts.apis.io/headnote/eligibility/headnote-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/headnote-eligibility.yml
created: '2026-07-17'
description: Headnote is a legal payments and accounts-receivable platform built specifically for law firms. Founded in 2016 by attorney Sarah Schaaf, it lets firms accept trust-compliant credit card and eCheck (ACH) payments via shareable payment links and a hosted client payment portal, then automates collections, AR tracking, and client NPS/satisfaction reporting. Headnote is designed to be 100% compliant with IOLTA rules, the ABA Model Rules of Professional Conduct, and lawyer trust/operating account requirements across all 50 states, and integrates with existing billing and practice-management software by attaching a Headnote payment link to invoices. Card and bank data are tokenized with Stripe and Plaid and the platform runs on AWS with PCI-compliant, encrypted-at-rest-and-in-transit infrastructure. Headnote was acquired by ASG LegalTech (an Alpine Investors platform, alongside PracticePanther, Bill4Time, and MerusCase) in 2020. It was surfaced in the API Evangelist network as a portfolio
  company of Uncork Capital. Headnote does not publish a public developer API, OpenAPI, or developer portal; this profile is an identity record.
image: https://headnote.com/assets/images/logo-without-tagline.svg
layout: provider
modified: '2026-07-19'
name: Headnote
nav: Providers
network: true
overview: 'Headnote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Payments, and Accounts Receivable.


  Headnote''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 19.5
      score: 12.0
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/headnote/headnote-2026-07-25T220819.png
security:
- kind: domain-security
  name: Headnote Domain Security
  slug: headnote-domain-security
  summary_line: TLSv1.3 · DMARC
slug: headnote
tags:
- Company
- Legal
- Legal Tech
- Payments
- Accounts Receivable
- Law Firms
- E Check
- ACH
- Credit Card Payments
- Trust Accounting
- IOLTA
- Compliance
website: https://headnote.com/
---
