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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://paytient.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paytient.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.paytient.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paytient.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paytient.com/terms
- group: start
  title: ''
  type: Login
  url: https://my.paytient.com/login
- group: auth
  title: ''
  type: Security
  url: https://www.paytient.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.paytient.com/security
- group: auth
  href: https://artifacts.apis.io/paytient/security/paytient-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paytient-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paytient/security/paytient-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paytient-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paytient/security/paytient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paytient-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/paytient/terms/paytient-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paytient-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paytient/privacy/paytient-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paytient-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paytient/compliance/paytient-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paytient-compliance.yml
- group: other
  href: https://artifacts.apis.io/paytient/eligibility/paytient-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paytient-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paytient/data-license/paytient-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paytient-data-license.yml
created: '2026-07-17'
description: Paytient operates a healthcare payments platform built around the Health Payment Account (HPA) — an interest-free, no-credit-check payment card that lets members pay for medical, dental, vision, pharmacy, and veterinary care and then repay on a self-selected schedule. It is distributed through employers, health plans, insurers, brokers, and providers to reduce out-of-pocket cost friction, and provides employer dashboards for tracking healthcare spend. Paytient is SOC 2 Type II audited and holds NMLS licensure (ID 2040265). The company was surfaced as a portfolio company of Felicis and added to the API Evangelist network; as of this pass it publishes no public developer API, SDKs, OpenAPI, or documentation surface — only a member/employer application and marketing site.
image: https://cdn.prod.website-files.com/631eddfd322acf4bde169f3f/69cd3cd08d2fab3a5a631e51_Paytient_Webclip_Webflow_256x256_Light.png
layout: provider
modified: '2026-07-20'
name: Paytient
nav: Providers
network: true
overview: 'Paytient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Healthcare, Payments, and Fintech.


  Paytient''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.1
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paytient/paytient-2026-08-07T191704.png
security:
- kind: domain-security
  name: Paytient Domain Security
  slug: paytient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paytient Vulnerability Disclosure
  slug: paytient-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Paytient Trust Center
  slug: paytient-trust-center
  summary_line: SOC 2
slug: paytient
tags:
- Company
- Financial Services
- Healthcare
- Payments
- Fintech
- Health Benefits
- Lending
website: https://paytient.com
---
