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
  href: https://artifacts.apis.io/primerevenue/security/primerevenue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primerevenue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primerevenue.com/
- group: company
  title: ''
  type: Blog
  url: https://primerevenue.com/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://primerevenue.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primerevenue.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://primerevenue.com/login/
- group: start
  title: ''
  type: SignUp
  url: https://primerevenue.com/request-demo/
- group: operate
  title: ''
  type: Support
  url: https://primerevenue.com/contact/
- group: auth
  title: ''
  type: Compliance
  url: https://primerevenue.com/primerevenue-security-compliance/
- group: design
  href: https://artifacts.apis.io/primerevenue/conformance/primerevenue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/primerevenue-conformance.yml
- group: other
  href: https://artifacts.apis.io/primerevenue/privacy/primerevenue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/primerevenue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/primerevenue/compliance/primerevenue-compliance.yml
  title: ''
  type: Attestations
  url: compliance/primerevenue-compliance.yml
created: '2026-07-17'
description: PrimeRevenue is a global financial technology company providing working capital and B2B payment solutions through a bank-agnostic, ERP-integrated platform. Its offerings include Supply Chain Finance (buyers extend payment terms while suppliers are paid early), Receivables Finance (suppliers sell invoices for early payment without buyer disclosure), Dynamic Discounting (early payment at variable discount rates), and Payments as a Service (a modern B2B payment layer). The platform manages more than $25B in daily assets, has accelerated over 12.5M invoices, and supports 30+ languages. PrimeRevenue does not publish a public developer portal or API documentation; this profile captures its corporate, security, and compliance surface. Backed by Battery Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/primerevenue.png
layout: provider
modified: '2026-07-20'
name: PrimeRevenue
nav: Providers
network: true
overview: 'PrimeRevenue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain Finance, Working Capital, B2B Payments, and Receivables Finance.


  PrimeRevenue''s developer surface includes engineering blog, pricing, signup flow, support, and 8 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/primerevenue/primerevenue-2026-09-02T152027.png
security:
- kind: domain-security
  name: PrimeRevenue Domain Security
  slug: primerevenue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: primerevenue
tags:
- Company
- Supply Chain Finance
- Working Capital
- B2B Payments
- Receivables Finance
- Dynamic Discounting
- Fintech
- Financial Services
website: https://primerevenue.com/
---
