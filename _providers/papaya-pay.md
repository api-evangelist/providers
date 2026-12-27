---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  url: https://papayapay.com/press
- group: company
  title: ''
  type: Website
  url: https://papayapay.com/
- group: operate
  title: ''
  type: Support
  url: https://papayapay.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://papayapay.com/compliance/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://papayapay.com/compliance/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://papayapay.com/
- group: design
  href: https://artifacts.apis.io/papaya-pay/conformance/papaya-pay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/papaya-pay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/papaya-pay/security/papaya-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papaya-pay-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/papaya-pay/terms/papaya-pay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/papaya-pay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/papaya-pay/privacy/papaya-pay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/papaya-pay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/papaya-pay/compliance/papaya-pay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/papaya-pay-compliance.yml
- group: other
  href: https://artifacts.apis.io/papaya-pay/eligibility/papaya-pay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/papaya-pay-eligibility.yml
created: '2026-07-17'
description: Papaya Payments is a Los Angeles based fintech that operates a mobile-first digital billing and bill-pay platform. Businesses in healthcare, government and municipalities, utilities, insurance, field services, and debt collection use Papaya to let their customers pay bills by photographing a paper statement or scanning a QR code and paying over SMS, email, or the Papaya iOS and Android apps, with no account or login required. Papaya advertises a Quickpay embeddable payment widget for paper-statement and portal integrations, and states that more than 2.5 million Americans have used the service. The company markets PCI, HIPAA, and SOC2 compliance. As of this profile Papaya publishes no public developer portal, API documentation, or API specification; it is a consumer-facing payments product rather than a developer platform. Backed by Bessemer Venture Partners.
image: https://cdn.prod.website-files.com/624088616766bb8382f0ef1a/66a2adc1b6557eb8df6ab696_Logo.svg
layout: provider
modified: '2026-10-06'
name: Papaya Pay
nav: Providers
network: true
overview: 'Papaya Pay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Bill Pay, and Billing.


  Papaya Pay''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 19.5
      score: 25.1
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/papaya-pay/papaya-pay-2026-08-07T191342.png
security:
- kind: domain-security
  name: Papaya Pay Domain Security
  slug: papaya-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: papaya-pay
tags:
- Company
- Fintech
- Payments
- Bill Pay
- Billing
- Digital Payments
- Consumer Finance
website: https://papayapay.com/
---
