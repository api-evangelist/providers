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
api_count: 1
apis:
- description: Provides programmatic access to UK Data Service data and services. Documentation is available at the Learning Hub. No public machine‑readable contract was found.
  name: UK Data Service API
  slug: uk-data-service-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/uk-data-service/hosts/uk-data-service-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uk-data-service-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ukdataservice.ac.uk/news/
- group: start
  title: ''
  type: Login
  url: https://beta.ukdataservice.ac.uk/myaccount/login
- group: auth
  href: https://artifacts.apis.io/uk-data-service/security/uk-data-service-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uk-data-service-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ukdataservice.ac.uk
- group: docs
  title: ''
  type: Documentation
  url: https://ukdataservice.ac.uk/learning-hub/
- group: start
  title: ''
  type: GettingStarted
  url: https://ukdataservice.ac.uk/learning-hub/
- group: operate
  title: ''
  type: Support
  url: https://ukdataservice.ac.uk/help/
- group: company
  title: ''
  type: Blog
  url: https://blog.ukdataservice.ac.uk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ukdataservice.ac.uk/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ukdataservice.ac.uk/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/uk-data-service/terms/uk-data-service-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uk-data-service-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uk-data-service/privacy/uk-data-service-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uk-data-service-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uk-data-service/eligibility/uk-data-service-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uk-data-service-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/uk-data-service/data-license/uk-data-service-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uk-data-service-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ukdataservice.ac.uk
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: The UK Data Service provides trusted access to the United Kingdom’s largest collection of economic, population and social research data for teaching, learning and public benefit. It offers data discovery, deposit, and a learning hub with training resources, supporting researchers, educators and policymakers to explore and analyse high-quality datasets across a wide range of disciplines.
image: https://ukdataservice.ac.uk/app/uploads/2020/09/splash.png
layout: provider
modified: '2026-10-14'
name: UK Data Service
nav: Providers
network: true
overview: 'UK Data Service is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Research, Education, and United Kingdom.


  UK Data Service''s developer surface includes documentation, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 19.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uk-data-service/uk-data-service-2026-11-03T145355.png
security:
- kind: domain-security
  name: UK Data Service Domain Security
  slug: uk-data-service-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uk-data-service
tags:
- Company
- Data
- Research
- Education
- United Kingdom
website: https://ukdataservice.ac.uk
---
