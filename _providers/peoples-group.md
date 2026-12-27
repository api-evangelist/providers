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
api_count: 5
apis:
- description: 'API-driven Interac e-Transfer for Canadian money movement, supporting Send Money, Request Money, Receive AutoDeposit, and Receive Question-and-Answer flows so program managers and fintech clients can '
  name: Peoples Group Interac e-Transfer API
  slug: peoples-group-interac-etransfer-api
- description: Electronic Funds Transfer API for pre-authorized debits and credits to and from Canadian-domiciled accounts in CAD and USD, used for disbursements, remittances, payroll, and loading prepaid cards, wit
  name: Peoples Group EFT API
  slug: peoples-group-eft-api
- description: Bill payment API that processes payments to more than 12,000 billers across Canada, with support for individual, batch, and recurring payments. Access is provided to Peoples Group clients; no public O
  name: Peoples Group Bill Pay API
  slug: peoples-group-bill-pay-api
- description: Real-time push-to-card disbursements via Visa Direct and Mastercard Send, letting clients pay out funds directly to eligible Visa and Mastercard cards for B2B and B2C use cases. Built on the card netw
  name: Peoples Group Push-to-Card API (Visa Direct & Mastercard Send)
  slug: peoples-group-push-to-card-api
- description: 'Prepaid and credit card issuing through Visa and Mastercard BIN sponsorship for fintech program managers in Canada, with the integration technology and APIs to launch and manage card programs. Access '
  name: Peoples Group Card Issuing
  slug: peoples-group-card-issuing
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/peoples-group/security/peoples-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peoples-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peoplesgroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.peoplesgroup.com/fintech/solutions/payments
- group: docs
  title: ''
  type: Documentation
  url: https://www.peoplesgroup.com/fintech
- group: operate
  title: ''
  type: Support
  url: https://www.peoplesgroup.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.peoplesgroup.com/personal/portal-login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peoplesgroup.com/about-us/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peoplesgroup.com/about-us/legal/privacy-security/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.peoplesgroup.com/about-us/legal/privacy-security
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/peoples-group-of-companies
- group: company
  title: ''
  type: Blog
  url: https://www.peoplesgroup.com/about-us/news-insights/press-releases
- group: design
  href: https://artifacts.apis.io/peoples-group/conformance/peoples-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peoples-group-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peoples-group/llms/peoples-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peoples-group-llms.txt
- group: commercial
  href: https://artifacts.apis.io/peoples-group/terms/peoples-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peoples-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peoples-group/privacy/peoples-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peoples-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peoples-group/eligibility/peoples-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peoples-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peoples-group/ai-preferences/peoples-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peoples-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peoples-group/data-license/peoples-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peoples-group-data-license.yml
created: '2026-07-24'
description: 'Peoples Group is the operating name of Peoples Trust Company, a Vancouver-based Canadian trust company and chartered-bank group founded in 1985 and owned by the Triple Five Group. Alongside its mortgage, deposit, and commercial-lending businesses, Peoples Group runs a fintech and payments arm that provides embedded banking-as-a-service to program managers, fintechs, brokers, and merchants across Canada: prepaid and credit card issuing under Visa and Mastercard BIN sponsorship, merchant acquiring, trust account services, and API-driven money movement including Interac e-Transfer (send, request money, and autodeposit), Electronic Funds Transfer (EFT) for CAD and USD debits and credits, bill payment to more than 12,000 Canadian billers, and push-to-card payouts via Visa Direct and Mastercard Send. In February 2026 Peoples Group partnered with Fiserv to build a next-generation, always-on payments platform carrying rich ISO 20022 data over direct connections to Canada''s payment
  systems, positioning it for Payments Canada''s Real-Time Rail. Its APIs are real and in production, but access is partnership- and sales-gated: there is no public self-serve developer portal, no downloadable OpenAPI/Swagger specification, and no public Postman workspace. Integration is arranged through a client relationship and the product documentation lives on the corporate fintech site.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Peoples Group
nav: Providers
network: true
overview: 'Peoples Group is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Canada, Banking as a Service, Card Issuing, and Money Movement.


  Peoples Group''s developer surface includes documentation, support, engineering blog, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    base: 22.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peoples-group/peoples-group-2026-09-02T151017.png
security:
- kind: domain-security
  name: Peoples Group Domain Security
  slug: peoples-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: peoples-group
tags:
- Payments
- Canada
- Banking as a Service
- Card Issuing
- Money Movement
- Interac e-Transfer
- EFT
- Bill Payments
- Merchant Acquiring
- Real-Time Payments
- ISO 20022
- BIN Sponsorship
website: https://www.peoplesgroup.com/
---
