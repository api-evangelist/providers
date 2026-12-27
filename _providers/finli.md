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
  type: Blog
  url: https://finli.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://finli.com/feed/
- group: company
  title: ''
  type: Website
  url: https://finli.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://finli.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://portal.finli.com/signup
- group: start
  title: ''
  type: Login
  url: https://portal.finli.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.finli.com/
- group: company
  title: ''
  type: Blog
  url: https://finli.com/learning-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finli.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finli.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://finli.com/compliance
- group: design
  href: https://artifacts.apis.io/finli/conformance/finli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finli-conformance.yml
- group: auth
  href: https://artifacts.apis.io/finli/security/finli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finli-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/finli/terms/finli-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finli-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finli/privacy/finli-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finli-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finli/eligibility/finli-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finli-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finli/ai-preferences/finli-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finli-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finli/data-license/finli-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finli-data-license.yml
created: '2026-07-17'
description: Finli is a financial technology platform serving two markets. For small and medium-sized businesses it provides a full digital back office — professional invoicing and quoting, payment processing (ACH, credit card, and Apple Pay), customer relationship management, inventory tracking, and autopay. For banks and credit unions it delivers those same tools as a white-labeled offering so financial institutions can attract and deepen small-business relationships, keep deposits, and own their customer data without taking on operational risk. Finli is SOC 2 Type II certified and PCI DSS compliant, and was founded by CEO Lori Shao. Added to the API Evangelist network as a Techstars portfolio company; Finli publishes no public developer API at this time.
image: https://finli.com/wp-content/uploads/2021/11/cropped-finli_circle_blue-larger-192x192.png
layout: provider
modified: '2026-10-06'
name: Finli
nav: Providers
network: true
overview: 'Finli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Invoicing, and Small Business.


  Finli''s developer surface includes engineering blog, pricing, signup flow, support, and 14 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 20.4
      score: 13.4
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finli/finli-2026-07-25T214532.png
security:
- kind: domain-security
  name: Finli Domain Security
  slug: finli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finli
tags:
- Company
- Fintech
- Payments
- Invoicing
- Small Business
- Billing
- Banking
- ACH
website: https://finli.com/
---
