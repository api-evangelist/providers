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
  href: https://artifacts.apis.io/one-data/security/one-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onedata.ai/
- group: operate
  title: ''
  type: Support
  url: https://onedata.ai/support/
- group: company
  title: ''
  type: Blog
  url: https://onedata.ai/newsroom/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onedata.ai/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onedata.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://onedata.ai/one-data-quality-and-information-security-standards/
- group: design
  href: https://artifacts.apis.io/one-data/conformance/one-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/one-data-conformance.yml
- group: operate
  title: ''
  type: Contact
  url: https://onedata.ai/contact/
- group: commercial
  href: https://artifacts.apis.io/one-data/terms/one-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/one-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/one-data/privacy/one-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/one-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/one-data/compliance/one-data-compliance.yml
  title: ''
  type: Attestations
  url: compliance/one-data-compliance.yml
created: '2026-07-17'
description: One Data is a German enterprise software company (onedata.ai, formerly onedata.de) whose AI-native platform transforms legacy and fragmented enterprise data into trusted, governed, AI-ready data products. Its capabilities span metadata management, data quality assurance, data-product lifecycle management, SAP BW migration optimization, process-mining foundations, and sovereign data management for public-sector organizations. One Data is certified to ISO 27001:2022, ISO 9001:2015, and TISAX, and is a portfolio company of HV Capital. As of this enrichment pass One Data publishes no public developer API, OpenAPI definition, developer portal, or GitHub organization — its customer portal and documentation are authentication-gated.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/one-data.png
layout: provider
modified: '2026-07-20'
name: One Data
nav: Providers
network: true
overview: 'One Data is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Data Management, Data Governance, and Data Quality.


  One Data''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/one-data/one-data-2026-08-07T190240.png
security:
- kind: domain-security
  name: One Data Domain Security
  slug: one-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: one-data
tags:
- Company
- Ai Enterprise Software
- Data Management
- Data Governance
- Data Quality
- Data Products
- Metadata Management
- Enterprise AI
- SAP
- Germany
website: https://onedata.ai/
---
