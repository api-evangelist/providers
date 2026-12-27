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
  url: https://www.earnup.com/
- group: start
  title: ''
  type: SignUp
  url: http://www.myearnup.com/
- group: company
  title: ''
  type: Blog
  url: https://earnup.com/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earnup.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earnup.com/terms-of-use/
- group: auth
  title: ''
  type: TrustCenter
  url: https://earnup.com/trust-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://earnup.com/trust-policy/
- group: auth
  title: ''
  type: Security
  url: https://earnup.com/trust-policy/
- group: auth
  href: https://artifacts.apis.io/earnup/security/earnup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/earnup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/earnup/security/earnup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnup-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/earnup/terms/earnup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/earnup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/earnup/privacy/earnup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/earnup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/earnup/compliance/earnup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/earnup-compliance.yml
- group: other
  href: https://artifacts.apis.io/earnup/eligibility/earnup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/earnup-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/earnup/data-license/earnup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/earnup-data-license.yml
created: '2026-07-17'
description: EarnUp is a San Francisco-based financial-wellness fintech that automates consumer debt paydown and savings. Using patented technology and predictive analytics, its platform lets people schedule and automatically make payments toward mortgages, auto loans, student loans, and other personal debt, and save for life events. EarnUp sells engagement and AI-advisor tooling to lenders, mortgage servicers, credit unions, employers, unions, and financial professionals, and reports that more than three million people have used the platform. Surfaced as a portfolio company of Bain Capital Ventures, this is a company profile in the API Evangelist network; EarnUp publishes no public developer API, so enrichment is limited to identity and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/earnup.png
layout: provider
modified: '2026-07-18'
name: EarnUp
nav: Providers
network: true
overview: 'EarnUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Debt Repayment, and Personal Finance.


  EarnUp''s developer surface includes signup flow, engineering blog, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earnup/earnup-2026-07-25T212702.png
security:
- kind: domain-security
  name: EarnUp Domain Security
  slug: earnup-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: EarnUp Vulnerability Disclosure
  slug: earnup-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: EarnUp Trust Center
  slug: earnup-trust-center
  summary_line: SOC 2 Type II, SOC 1 Type II, ISO 27001, CSA CAIQ
slug: earnup
tags:
- Company
- Fintech
- Financial Services
- Debt Repayment
- Personal Finance
- Payments
- Financial Wellness
- Lending
website: https://www.earnup.com/
---
