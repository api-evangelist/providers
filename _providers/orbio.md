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
  url: https://www.orbio.earth/
- group: company
  title: ''
  type: About
  url: https://www.orbio.earth/about
- group: other
  title: ''
  type: Platform
  url: https://www.orbio.earth/platform
- group: commercial
  title: ''
  type: Pricing
  url: https://www.orbio.earth/demo
- group: company
  title: ''
  type: Blog
  url: https://www.orbio.earth/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbio.earth/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbio.earth/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Orbio-Earth
- group: auth
  href: https://artifacts.apis.io/orbio/security/orbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/orbio/llms/orbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/orbio/terms/orbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orbio/privacy/orbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orbio/eligibility/orbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orbio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orbio/data-license/orbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orbio-data-license.yml
created: '2026-07-17'
description: Orbio Earth is a climate-tech company (founded 2021; Dover, Delaware, USA and Cologne, Germany) that turns open satellite data into industrial methane intelligence for the energy sector. Its platform detects, quantifies, and tracks methane emissions from oil-and-gas infrastructure globally at asset level with a roughly 5-day revisit rate, using multispectral imagery (Sentinel-2, Landsat 8/9, EMIT) and machine learning, plus Bayesian uncertainty estimation. Customers — oil-and-gas operators and private-equity firms — use it for super-emitter identification, historical trend and root-cause analysis, and compliance with emerging methane regulation. Platform access is offered via the web application or a sales-gated data API integration; there is no public self-serve developer portal, OpenAPI, or SDK. Orbio also publishes the open-source Project Eucalyptus methane-detection pipelines on GitHub for research use.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orbio.png
layout: provider
modified: '2026-07-20'
name: Orbio
nav: Providers
network: true
overview: 'Orbio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Methane, Emissions Monitoring, and Satellite.


  Orbio''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 13.2
      score: 3.5
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orbio/orbio-2026-08-07T190837.png
security:
- kind: domain-security
  name: Orbio Domain Security
  slug: orbio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: orbio
tags:
- Company
- Climate
- Methane
- Emissions Monitoring
- Satellite
- Remote Sensing
- Geospatial
- Oil and Gas
- Environmental
- Machine Learning
website: https://www.orbio.earth/
---
