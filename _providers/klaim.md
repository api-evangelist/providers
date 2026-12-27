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
  url: https://klaim.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klaim.ai/terms/uae
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klaim.ai/privacy/uae
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/klaim-ai/
- group: auth
  href: https://artifacts.apis.io/klaim/security/klaim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klaim-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/klaim/llms/klaim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klaim-llms.txt
- group: commercial
  href: https://artifacts.apis.io/klaim/terms/klaim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klaim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klaim/privacy/klaim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klaim-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klaim/eligibility/klaim-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klaim-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klaim/ai-preferences/klaim-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klaim-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klaim/data-license/klaim-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klaim-data-license.yml
created: '2026-07-17'
description: Klaim (Klaim Kapital Technologies Limited / Klaim Holdings Limited) is an Abu Dhabi-founded, UAE-based healthcare fintech that advances working capital against receivables. Healthcare providers, real estate brokers and SMEs submit unpaid insurance claims or invoices, Klaim's AI evaluates and prices the risk in real time, and Klaim advances up to 90% of face value within 24 hours, collecting only when the payer or client settles. Products span Klaim Health (insurance claim advances plus AI denial prediction), Klaim Flow (SME receivables purchasing with an escrow model), Klaim Estate (real estate commission advances) and Klaim Eligible (insurance eligibility verification). Founded in December 2019 by Karim Dakki and Ahmad Ghafour, backed by Techstars, and operating across the GCC, North Africa and Turkey. Klaim publishes no public developer portal, API documentation or machine-readable API description at this time.
image: https://klaim.ai/logo-dark.svg
layout: provider
modified: '2026-07-19'
name: Klaim
nav: Providers
network: true
overview: Klaim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Healthcare, and Insurance.
random_paper: 6
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klaim/klaim-2026-07-25T223927.png
security:
- kind: domain-security
  name: Klaim Domain Security
  slug: klaim-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: klaim
tags:
- Company
- Financial Services
- Fintech
- Healthcare
- Insurance
- Claims
- Invoice Financing
- Working Capital
- Receivables
- Embedded Finance
- Real Estate
- United Arab Emirates
website: https://klaim.ai/
---
