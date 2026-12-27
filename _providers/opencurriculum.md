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
  href: https://artifacts.apis.io/opencurriculum/security/opencurriculum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencurriculum-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://opencurriculum.org/blog/
- group: company
  title: ''
  type: Website
  url: https://opencurriculum.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencurriculum
- group: operate
  title: ''
  type: Support
  url: mailto:hello@opencurriculum.org
created: '2026-07-17'
description: OpenCurriculum is a nonprofit education-technology organization (a Y Combinator alum) that builds curriculum-planning software for K-12 schools. Its web application helps teachers and administrators create and organize lesson plans, unit plans, and courses; draw on a curated library of high-quality, ready-to-go teaching ideas, resources, and strategies; align instruction to standards and learning goals; collaborate with colleagues on instructional design; and track progress through planner, calendar, and semester views with alignment analytics. The organization is based in Sacramento, California. As of this enrichment pass OpenCurriculum publishes no public API, developer portal, SDK, OpenAPI specification, webhooks, or /.well-known discovery surface; it maintains a small public GitHub organization (one public repository, "flow", an open-source learning-app maker). This profile therefore carries company identity only, with no API artifacts to enrich.
image: https://opencurriculum.org/favicon.ico
layout: provider
modified: '2026-10-06'
name: Opencurriculum
nav: Providers
network: true
overview: 'Opencurriculum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Curriculum, and K-12.


  Opencurriculum''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.25
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opencurriculum/opencurriculum-2026-08-07T190542.png
security:
- kind: domain-security
  name: Opencurriculum Domain Security
  slug: opencurriculum-domain-security
  summary_line: TLSv1.2
slug: opencurriculum
tags:
- Company
- Education
- EdTech
- Curriculum
- K-12
- Lesson Planning
- Teaching
- Non-Profit
website: https://opencurriculum.org/
---
