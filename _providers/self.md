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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://self.inc/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.self.inc/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.self.inc/blog/how-to-build-credit
- group: operate
  title: ''
  type: Support
  url: https://support.self.inc
- group: start
  title: ''
  type: SignUp
  url: https://www.self.inc/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.self.inc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.self.inc/privacy-policy
- group: auth
  href: https://artifacts.apis.io/self/security/self-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/self-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.self.inc/trust
- group: auth
  href: https://artifacts.apis.io/self/security/self-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/self-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/self/terms/self-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/self-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/self/privacy/self-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/self-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/self/compliance/self-compliance.yml
  title: ''
  type: Attestations
  url: compliance/self-compliance.yml
- group: other
  href: https://artifacts.apis.io/self/eligibility/self-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/self-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/self/data-license/self-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/self-data-license.yml
created: '2026-07-17'
description: Self (Self Financial, Inc.) is a fintech platform that helps people build credit, savings, and access to cash through a small set of consumer financial products. Its Credit Builder Account pairs a small installment loan with a locked savings deposit and reports on-time payments to all three major credit bureaus; the Self Secured Credit Card requires no credit check, and Rent & Bills Reporting and Self Cash round out the lineup. Self serves several million members and is a Techstars portfolio company. It is a consumer-facing product with no public developer API or documentation surface at this time; this profile captures the company's public identity, security posture, and compliance certifications.
image: https://www.self.inc/static/Self_Logo.png
layout: provider
modified: '2026-07-21'
name: Self
nav: Providers
network: true
overview: 'Self is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Building, Consumer Finance, and Banking.


  Self''s developer surface includes pricing, engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 20.4
      score: 12.5
      weight: 0.15
    base: 18.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/self/self-2026-09-02T154817.png
security:
- kind: domain-security
  name: Self Domain Security
  slug: self-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Self Trust Center
  slug: self-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, PCI DSS
slug: self
tags:
- Company
- Fintech
- Credit Building
- Consumer Finance
- Banking
- Financial Services
- Credit Cards
- Lending
website: https://self.inc/
---
