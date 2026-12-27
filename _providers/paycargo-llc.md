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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-facing PayCargo API for retrieving charges due, processing payments, and reconciling transactions directly from a customer's accounting or transportation-management system. Uses GET and POST c
  name: PayCargo Platform API
  slug: paycargo-platform-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/paycargo-llc/security/paycargo-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paycargo-llc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paycargo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.paycargo.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.paycargo.com/
- group: operate
  title: ''
  type: Support
  url: https://paycargo.com/contact-sales/
- group: build
  title: ''
  type: Integrations
  url: https://paycargo.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://paycargo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://paycargo.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://paycargo.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://go.paycargo.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paycargo.com/platform-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paycargo.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://paycargo.com/security-compliance/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.paycargo.com/product-updates/
- group: agent
  href: https://artifacts.apis.io/paycargo-llc/llms/paycargo-llc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paycargo-llc-llms.txt
- group: design
  href: https://artifacts.apis.io/paycargo-llc/conformance/paycargo-llc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paycargo-llc-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/paycargo-llc/terms/paycargo-llc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paycargo-llc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paycargo-llc/compliance/paycargo-llc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paycargo-llc-compliance.yml
- group: other
  href: https://artifacts.apis.io/paycargo-llc/eligibility/paycargo-llc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paycargo-llc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paycargo-llc/ai-preferences/paycargo-llc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paycargo-llc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paycargo-llc/data-license/paycargo-llc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paycargo-llc-data-license.yml
created: '2026-07-17'
description: PayCargo, LLC is a fintech platform for the global logistics and freight industry, providing digital freight-payment processing, accounts-payable automation, and supply-chain payment visibility. Founded in 2007, PayCargo connects payers (shippers, freight forwarders, cargo owners) with vendors (carriers, terminals, warehouses, and other logistics providers) so freight charges can be paid electronically via ACH, credit card, or prepaid funds for faster cargo release. The platform spans ocean, air, and intermodal freight and offers products including PayCargo Payments, AP Automation, the Container Payment Portal, PayCargo Finance, and document/response automation. PayCargo exposes a partner-facing API (GET/POST) for retrieving charges due, processing payments, and reconciling transactions directly from a customer's own accounting/TMS systems, alongside EDI and SFTP integration options. API access is provisioned to partners rather than published as an open developer portal.
image: https://paycargo.com/wp-content/uploads/2026/02/PayCargo_featured_2026.webp
layout: provider
modified: '2026-07-20'
name: PayCargo
nav: Providers
network: true
overview: 'PayCargo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Freight, Logistics, and Supply Chain.


  PayCargo''s developer surface includes documentation, support, engineering blog, pricing, signup flow, changelog, and 15 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 19.5
      score: 24.1
      weight: 0.15
    base: 26.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 26.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paycargo-llc/paycargo-llc-2026-08-07T191629.png
security:
- kind: domain-security
  name: PayCargo Domain Security
  slug: paycargo-llc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paycargo-llc
tags:
- Company
- Payments
- Freight
- Logistics
- Supply Chain
- Fintech
- Accounts Payable
- Shipping
website: https://paycargo.com/
---
