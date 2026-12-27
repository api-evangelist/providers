---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://83sciences.ai/blog
- group: auth
  href: https://artifacts.apis.io/83-sciences/security/83-sciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/83-sciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://83sciences.ai
- group: start
  title: ''
  type: Login
  url: https://platform.83sciences.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/83sciences.ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/83sciences
created: '2026-07-17'
description: 83 Sciences is an AI-native materials-discovery company (Y Combinator Summer 2026) that helps research labs unlock value from unpublished and discarded experimental data. Roughly 90% of experimental data never reaches publication; 83 Sciences works on-site with researchers to capture and structure that hidden data into a queryable database, then applies AI-powered analysis and generative models to learn from a lab's full experimental history — including failed experiments — to surface novel materials, co-authored manuscripts, and patents. Founded by researchers from MIT, Stanford, Harvard, and Columbia and based in San Francisco. The company currently ships no public API or developer surface; this profile tracks its identity for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/83-sciences.png
layout: provider
modified: '2026-10-06'
name: 83 Sciences
nav: Providers
network: true
overview: '83 Sciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Materials Science, Artificial Intelligence, Research Data, and Scientific Discovery.


  83 Sciences'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.84
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/83-sciences/83-sciences-2026-07-25T181237.png
security:
- kind: domain-security
  name: 83 Sciences Domain Security
  slug: 83-sciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 83-sciences
tags:
- Company
- Materials Science
- Artificial Intelligence
- Research Data
- Scientific Discovery
- Life Sciences
- Machine Learning
website: https://83sciences.ai
---
