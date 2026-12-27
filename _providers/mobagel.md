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
  type: Blog
  url: https://www.mobagel.com/blog
- group: auth
  href: https://artifacts.apis.io/mobagel/security/mobagel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobagel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobagel.com
- group: build
  href: https://artifacts.apis.io/mobagel/packages/mobagel-packages.yml
  title: ''
  type: Packages
  url: packages/mobagel-packages.yml
- group: build
  href: https://artifacts.apis.io/mobagel/packages/mobagel-packages.yml
  title: ''
  type: SDKs
  url: packages/mobagel-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MoBagel
- group: start
  title: ''
  type: Login
  url: https://app.8ndpoint.com
- group: operate
  title: ''
  type: Support
  url: https://us.mobagel.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.mobagel.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.mobagel.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/mobagel/terms/mobagel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mobagel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mobagel/privacy/mobagel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mobagel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mobagel/eligibility/mobagel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mobagel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mobagel/data-license/mobagel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mobagel-data-license.yml
created: '2026-07-17'
description: MoBagel is an AI and automated machine learning (AutoML) company founded in 2015 and headquartered in San Jose, California, with offices across seven global locations. Its flagship Decanter AI platform lets business users build machine learning models and generate predictions without a data science background, spanning AutoML, automated time-series forecasting (AutoTSF), MLOps, DataOps, and a generative-BI suite (Generative BI, Generative ETL, Generative Expert) now surfaced through the 8ndpoint product and a family of vertical AI agents for marketing, supply chain, finance, and manufacturing. MoBagel exposes Decanter AI programmatically through an official first-party Python SDK (decanter-ai-sdk) that authenticates with an API key and drives data upload, model training, and prediction. Backed by 500 Global.
image: https://cdn.prod.website-files.com/67205451fb764a57c45b16fd/6837ce4db49cc91f524bfb72_logo%20m.png
layout: provider
modified: '2026-10-06'
name: Mobagel
nav: Providers
network: true
overview: 'Mobagel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, AutoML, and Data Science.


  Mobagel''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mobagel/mobagel-2026-08-07T183842.png
security:
- kind: domain-security
  name: Mobagel Domain Security
  slug: mobagel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mobagel
tags:
- Company
- Artificial Intelligence
- Machine Learning
- AutoML
- Data Science
- Predictive Analytics
- Business Intelligence
- MLOps
website: https://mobagel.com
---
