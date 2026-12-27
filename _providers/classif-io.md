---
access_model:
  confidence: low
  label: Pricing not determined — a trial preceded paid volume-based tiers, but no price was ever published on a surface that survives
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - archive
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: One of the sixteen demo classification APIs Classif.io advertised, named "Fashion Style classification API" in the site navigation of the last archived capture of the homepage (2025-03-21). What the A
  name: Classif.io Fashion Style Classification API
  slug: fashion-style-classification-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/classif-io/plans/classif-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classif-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/classif-io/rate-limits/classif-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/classif-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/classif-io/finops/classif-io-finops.yml
  title: ''
  type: FinOps
  url: finops/classif-io-finops.yml
- group: company
  title: ''
  type: Website
  url: https://classif.io
- group: design
  href: https://artifacts.apis.io/classif-io/json-ld/classif-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/classif-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/classif-io/rules/classif-io-rules.yml
  title: ''
  type: Spectral
  url: rules/classif-io-rules.yml
- group: design
  href: https://artifacts.apis.io/classif-io/lifecycle/classif-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/classif-io-lifecycle.yml
coverage:
  checked: '2026-09-05'
  detail: 'Classif.io is gone, not merely unreachable: the .io registration has lapsed, the zone publishes no NS records, every resolver returns NXDOMAIN, and the registry operator''s RDAP endpoint answers HTTP 404 for the domain object, so the site, the Fashion Style Classification API page and every /.well-known/, /openapi.json and GraphQL probe fail at DNS before an HTTP request is made; the Internet Archive holds the homepage only — 18 rows, nothing after 2025-03-21, not one capture of any subpage — so no contract survives anywhere to harvest.'
  evidence:
  - status: 0
    url: https://www.classif.io/fashion-style-classification-api/
  - status: 0
    url: https://www.classif.io/
  - status: 0
    url: https://api.classif.io/openapi.json
  - status: 404
    url: https://rdap.identitydigital.services/rdap/domain/classif.io
  - status: 200
    url: https://registry.npmjs.org/-/v1/search?text=classif.io
  - status: 404
    url: https://api.github.com/orgs/classif-io
  - status: 200
    url: http://web.archive.org/cdx/search/cdx?url=classif.io&matchType=domain
  reason: defunct
  state: none
created: '2025-03-01'
description: 'Classif.io was a machine-learning classification service that offered to build a custom classification model from a written description of the customer''s task, publish it as a REST API, and let prospects try an interactive demo before buying. Its site listed sixteen such demo APIs — Fashion Style Classification, Custom Car Part Identification, Surgical Instrument Classification, Retail Planogram Compliance and others — each on its own landing page, alongside a "describe your use case" intake form. The homepage credited Kindwise, the team behind Plant.id, Insect.id, Mushroom ID and crop.health, as the maker. The service is retired: the classif.io domain is no longer registered, the last live capture of the site is 2025-03-21, and no developer documentation, OpenAPI definition or other machine-readable contract survives in any public archive. See lifecycle/classif-io-lifecycle.yml for the retirement evidence.'
finops:
- has_sources: true
  method: probed
  name: Classif.io Finops
  primary_unit: ''
  service_category: API
  slug: classif-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/classif-io.png
jsonld:
- class_count: 13
  name: Classif Io Context
  property_count: 0
  slug: classif-io-context
layout: provider
modified: '2026-09-16'
name: Classif.io
nav: Providers
network: true
overview: 'Classif.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, Classification, Computer Vision, Fashion, and Image Recognition.


  The Classif.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Classif.io Plans Pricing
  plan_count: 0
  slug: classif-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Classif.io Rate Limits
  slug: classif-io-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Classif.io API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: classif-io-rules
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 10.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 11.4
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: classif-io
tags:
- Apparel
- Classification
- Computer Vision
- Fashion
- Image Recognition
- Machine Learning
- Recommendations
website: https://classif.io
---
