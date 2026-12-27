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
  href: https://artifacts.apis.io/pathgather/security/pathgather-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathgather-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pathgather.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pathgather
- group: build
  href: https://artifacts.apis.io/pathgather/packages/pathgather-packages.yml
  title: ''
  type: Packages
  url: packages/pathgather-packages.yml
created: '2026-07-17'
description: 'Pathgather was an enterprise Learning Experience Platform (LXP), founded in 2012 and headquartered in New York City, that helped large enterprises curate, share, and track learning content across their existing learning ecosystems. Backed by Bloomberg Beta and Techstars, Pathgather (co-founded by CEO Eric Duffy) was one of the companies that established the LXP category before being acquired by Degreed in June 2018; all employees joined Degreed and the standalone product was wound down. Pathgather exposed a REST API in its operating years (a community Python client, tonybaloney/pathgather, remains on PyPI as historical evidence), but the company no longer operates independently: the pathgather.com domain is now parked and publishes no live API, developer portal, or documentation surface. This profile is retained in the API Evangelist network as an acquired/defunct company record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pathgather.png
layout: provider
modified: '2026-07-20'
name: Pathgather
nav: Providers
network: true
overview: Pathgather is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Learning Experience Platform, Corporate Learning, EdTech, and Enterprise Software.
random_paper: 24
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 18.4
      score: 1.4
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pathgather/pathgather-2026-08-07T191547.png
security:
- kind: domain-security
  name: Pathgather Domain Security
  slug: pathgather-domain-security
  summary_line: no transport/DNS hardening detected
slug: pathgather
tags:
- Company
- Learning Experience Platform
- Corporate Learning
- EdTech
- Enterprise Software
- Acquired
- Software-as-a-Service
website: https://pathgather.com/
---
