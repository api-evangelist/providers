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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://somatus.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/somatus_stock/
- group: start
  title: ''
  type: Portal
  url: https://connect.renaliq.com/
- group: start
  title: ''
  type: Login
  url: https://my.somatus.com/#/auth/login
- group: operate
  title: ''
  type: Support
  url: https://somatus.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://somatus.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://somatus.com/blog/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://somatus.com/inthenews/
- group: learn
  title: ''
  type: Webinars
  url: https://somatus.com/webinars/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://somatus.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://somatus.com/privacy-policy/
- group: commercial
  title: ''
  type: NoticeOfPrivacyPractices
  url: https://somatus.com/notice-of-privacy-practices/
- group: auth
  title: ''
  type: Compliance
  url: https://somatus.com/health-equity/
- group: company
  title: ''
  type: Careers
  url: https://careers.somatus.com/career-home/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/somatus-care
- group: agent
  href: https://artifacts.apis.io/somatus/llms/somatus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/somatus-llms.txt
- group: design
  href: https://artifacts.apis.io/somatus/conformance/somatus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/somatus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/somatus/security/somatus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somatus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/somatus/terms/somatus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/somatus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/somatus/privacy/somatus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/somatus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/somatus/compliance/somatus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/somatus-compliance.yml
- group: other
  href: https://artifacts.apis.io/somatus/eligibility/somatus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/somatus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/somatus/data-license/somatus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/somatus-data-license.yml
created: '2026-07-31'
description: Somatus is a value-based kidney and heart care management company founded in 2016 and headquartered in McLean, Virginia. It partners with health plans, provider groups and nephrology practices to slow the progression of chronic kidney disease (CKD), end-stage kidney disease (ESKD) and congestive heart failure, surrounding patients with in-home and virtual care teams of nurses, community health workers, pharmacists, dietitians and social workers across all 50 states and DC. Its proprietary RenalIQ technology platform applies predictive analytics and machine learning across claims, clinical and social data to prioritize interventions, and is surfaced to partners through a patient portal and a provider/health-plan self-service portal. Somatus is HITRUST CSF certified and holds NCQA accreditations for Case Management, Population Health and Health Equity. Somatus publishes no public developer program, API documentation or machine-readable API contract; RenalIQ is delivered as a partner
  portal rather than a public API.
image: https://somatus.com/wp-content/uploads/2021/12/somatus-logo-2026-triangle.png
layout: provider
modified: '2026-07-31'
name: Somatus
nav: Providers
network: true
overview: 'Somatus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Kidney Care, Value-Based Care, and Chronic Care Management.


  Somatus'' developer surface includes developer portal, support, engineering blog, and 20 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 12.1
      score: 17.0
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/somatus/somatus-2026-09-02T160152.png
security:
- kind: domain-security
  name: Somatus Domain Security
  slug: somatus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: somatus
tags:
- Company
- Healthcare
- Kidney Care
- Value-Based Care
- Chronic Care Management
- Population Health
- Health Plans
- Nephrology
- Care Management
- Predictive Analytics
website: https://somatus.com/
---
