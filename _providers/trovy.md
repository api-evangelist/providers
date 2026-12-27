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
  href: https://artifacts.apis.io/trovy/security/trovy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trovy-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://trovy.com
- group: operate
  title: Support
  type: Support
  url: https://trovy.com/contact-us
- group: operate
  title: FAQ
  type: FAQ
  url: https://trovy.com/faqs
- group: company
  title: Blog
  type: Blog
  url: https://trovy.com/insights
- group: commercial
  title: Pricing
  type: Pricing
  url: https://trovy.com/servicing-fee-schedule
- group: start
  title: Sign Up
  type: SignUp
  url: https://trovy.com/apply
- group: start
  title: Login
  type: Login
  url: https://trovy.com/app/login
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://trovy.com/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://trovy.com/privacy-policy
- group: company
  title: Careers
  type: Careers
  url: https://trovy.com/careers
- group: company
  title: About
  type: About
  url: https://trovy.com/company
- group: commercial
  title: Licenses
  type: Licenses
  url: https://trovy.com/licenses
- group: agent
  href: https://artifacts.apis.io/trovy/llms/trovy-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/trovy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trovy/terms/trovy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trovy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trovy/privacy/trovy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trovy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trovy/eligibility/trovy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trovy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trovy/data-license/trovy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trovy-data-license.yml
created: '2026-07-17'
description: Trovy (Trovy Technologies, Inc.) is a Kleiner Perkins-backed fintech building "the homeowner platform" -- consumer credit products that turn home equity into a flexible financial tool. Its flagship Trovy HELOC Card is a credit card powered by home equity with variable APRs as low as 5.99%, alongside the Trovy 1Loan home-equity loan, with preapproval in minutes and rewards, balance-transfer, and payment-calculator features. Trovy is a consumer product and publishes no public developer API, docs, or SDK surface as of July 2026.
image: https://trovy.com/favicon.svg
layout: provider
modified: '2026-07-21'
name: Trovy
nav: Providers
network: true
overview: 'Trovy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, HELOC, Home Equity, and Credit Cards.


  Trovy''s developer surface includes support, FAQ, engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trovy/trovy-2026-09-02T164320.png
security:
- kind: domain-security
  name: Trovy Domain Security
  slug: trovy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trovy
tags:
- Company
- Fintech
- HELOC
- Home Equity
- Credit Cards
- Lending
- Consumer Finance
website: https://trovy.com
---
