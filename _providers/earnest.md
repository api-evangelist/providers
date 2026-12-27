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
  type: Website
  url: https://www.earnest.com
- group: company
  title: ''
  type: Blog
  url: https://www.earnest.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.earnest.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://www.earnest.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.earnest.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.earnest.com/privacy
- group: auth
  href: https://artifacts.apis.io/earnest/security/earnest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnest-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/earnest/terms/earnest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/earnest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/earnest/privacy/earnest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/earnest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/earnest/eligibility/earnest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/earnest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/earnest/ai-preferences/earnest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/earnest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/earnest/data-license/earnest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/earnest-data-license.yml
created: '2026-07-17'
description: Earnest is a technology-driven consumer finance lender headquartered in San Francisco, offering student loan refinancing, private student loans, Parent PLUS loan refinancing, and personal loans through Earnest Operations LLC and its bank partner FinWise Bank. Founded in 2013 and backed by investors including Andreessen Horowitz (a16z), Battery Ventures, and Slow Ventures, Earnest uses data-driven underwriting and merit-based pricing to serve borrowers, reporting more than $24 billion in student loans refinanced and over 420,000 clients. Earnest is a consumer-facing lending brand and does not currently publish a public developer API, developer portal, or API reference; this profile captures its public web, security, and legal surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/earnest.png
layout: provider
modified: '2026-07-18'
name: Earnest
nav: Providers
network: true
overview: 'Earnest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Student Loans, and Personal Loans.


  Earnest''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 18.4
      score: 13.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Earnest Domain Security
  slug: earnest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: earnest
tags:
- Company
- Fintech
- Lending
- Student Loans
- Personal Loans
- Consumer Finance
- Loan Refinancing
website: https://www.earnest.com
---
