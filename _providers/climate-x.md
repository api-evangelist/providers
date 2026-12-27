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
  url: https://www.climate-x.com
- group: company
  title: ''
  type: Blog
  url: https://www.climate-x.com/articles
- group: operate
  title: ''
  type: Support
  url: https://www.climate-x.com/faqs
- group: start
  title: ''
  type: Login
  url: https://spectra.climate-x.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.climate-x.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.climate-x.com/legals/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.climate-x.com/legals/privacy-policy
- group: auth
  href: https://artifacts.apis.io/climate-x/conformance/climate-x-conformance.yml
  title: ''
  type: Compliance
  url: conformance/climate-x-conformance.yml
- group: design
  href: https://artifacts.apis.io/climate-x/conformance/climate-x-conformance.yml
  title: ''
  type: Conformance
  url: conformance/climate-x-conformance.yml
- group: design
  href: https://artifacts.apis.io/climate-x/lifecycle/climate-x-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/climate-x-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/climate-x/security/climate-x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climate-x-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/climate-x/llms/climate-x-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/climate-x-llms.txt
- group: commercial
  href: https://artifacts.apis.io/climate-x/terms/climate-x-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/climate-x-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/climate-x/privacy/climate-x-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/climate-x-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/climate-x/data-license/climate-x-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/climate-x-data-license.yml
created: '2026-07-17'
description: Climate X is a London-headquartered climate risk analytics company that translates physical climate hazards into financial loss metrics for banks, insurers, asset managers, real estate firms, and consultancies. Its Spectra product models a range of physical climate hazards across roughly 1.5 billion global assets under multiple emissions scenarios and time horizons, delivering asset- and portfolio-level annual loss, probability, and severity estimates via a web platform, CSV export, BI tools, and an Enterprise API. Additional products include Adapt (adaptation capex and ROI), Carta (global asset location and exposure mapping), and Adaptation Finance. Climate X is ISO/IEC 27001 and ISO 14001 certified and a certified B Corporation. The Enterprise API is currently gated behind sales, so no public OpenAPI, SDK, or developer portal is available.
image: https://www.climate-x.com/images/page-assets/home/2025_cx_web_home_create-account.jpg
layout: provider
modified: '2026-07-18'
name: Climate-X
nav: Providers
network: true
overview: 'Climate-X is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Climate Risk, Climate Data, and Financial Risk.


  Climate-X''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 16.6
      score: 19.0
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 19.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/climate-x/climate-x-2026-07-25T205623.png
security:
- kind: domain-security
  name: Climate-X Domain Security
  slug: climate-x-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: climate-x
tags:
- Company
- Enterprise
- Climate Risk
- Climate Data
- Financial Risk
- Analytics
- Sustainability
- ESG
- Real Estate
- Insurance
- Banking
website: https://www.climate-x.com
---
