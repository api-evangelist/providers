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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/tower-international/security/tower-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tower-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autokiniton.com/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Tower_International
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tower-international
- group: design
  href: https://artifacts.apis.io/tower-international/vocabulary/tower-international-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tower-international-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tower-international/json-ld/tower-international-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/tower-international-context.jsonld
created: '2026-03-24'
description: Tower International was a global manufacturer of engineered structural metal components and assemblies for the automotive industry, primarily serving original equipment manufacturers (OEMs). The company supplied body-structure stampings, frame and chassis structures, and complex welded assemblies for cars, crossovers, pickups, and SUVs. Tower International was acquired by Autokiniton Global Group in 2019 and merged with L&W Group to form the second largest Body-in-White and vehicle frame supplier in North America. As a private manufacturing company with no public developer API offering, Tower International does not expose public REST or web APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tower-international.png
jsonld:
- class_count: 20
  name: Tower International Context
  property_count: 0
  slug: tower-international-context
layout: provider
modified: '2026-05-03'
name: Tower International
nav: Providers
network: true
overview: 'Tower International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Manufacturing, Metal Stamping, Structural Components, and Autokiniton.


  The Tower International catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: Phoenix Tower International Closes on the Acquisition of ...
  url: https://www.prnewswire.com/news-releases/phoenix-tower-international-closes-on-the-acquisition-of-approximately-3-700-sites-from-bouygues-telecom-and-sfr-302649279.html
- date: ''
  title: Phoenix Tower International buys TowerTel in Italy
  url: https://www.lightreading.com/5g/phoenix-tower-international-buys-towertel-in-italy
- date: ''
  title: DRONE VOLT announces the signing of a major service ...
  url: https://www.actusnews.com/en/dronevolt/pr/2026/01/26/drone-volt-announces-the-signing-of-a-major-service-contract-with-phoenix-tower-international-to-support-its-digital-twin
- date: ''
  title: Phoenix Tower International to acquire 3700 sites from ...
  url: https://www.linkedin.com/posts/phoenix-tower-international_phoenix-tower-international-enters-exclusive-activity-7356301560441700352-jazK
- date: ''
  title: BCLP advises the shareholders of Infracos on its ...
  url: https://www.bclplaw.com/en-US/events-insights-news/bclp-advises-the-shareholders-of-infracos-on-its-acquisition-by-phoenix-tower-international-pti.html
random_paper: 6
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 10.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tower-international/tower-international-2026-06-20T195504.png
security:
- kind: domain-security
  name: Tower International Domain Security
  slug: tower-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tower-international
tags:
- Automotive
- Manufacturing
- Metal Stamping
- Structural Components
- Autokiniton
- Fortune 1000
website: https://www.autokiniton.com/
---
