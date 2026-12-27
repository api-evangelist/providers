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
- group: other
  href: https://artifacts.apis.io/planet-a-foods/hosts/planet-a-foods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planet-a-foods-hosts.yml
- group: other
  href: https://artifacts.apis.io/planet-a-foods/vendors/planet-a-foods-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planet-a-foods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/planet-a-foods/security/planet-a-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planet-a-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.planet-a-foods.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planet-a-foods.com/privacy-policy.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.planet-a-foods.com/press.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/planetafoods/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.planet-a-foods.com/privacy-policy.html
coverage:
  checked: '2026-12-23'
  detail: Planet A Foods GmbH sells fermentation-made food ingredients (ChoViva, Cocoa Booster) to manufacturers; its GitHub Pages site (home, mission, careers, press, contact, imprint, privacy) links no docs, developer portal, API or contract, and llms.txt, security.txt and api.planet-a-foods.com do not answer.
  evidence:
  - status: 200
    url: https://www.planet-a-foods.com/
  - status: 200
    url: https://www.planet-a-foods.com/sitemap.xml
  - status: 404
    url: https://www.planet-a-foods.com/llms.txt
  - status: 404
    url: https://www.planet-a-foods.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Planet A Foods GmbH (Planegg, near Munich, Germany) is a Y Combinator-backed food technology company that uses a fermentation platform to turn locally available crops into climate-resilient ingredient alternatives for food manufacturers, including its ChoViva cocoa-free chocolate brand and a Cocoa Booster ingredient, alongside coffee, nut and specialty-fat solutions designed to reduce dependence on climate-threatened and regulated raw materials. It publishes no public API, developer portal or machine-readable contract.
image: https://www.planet-a-foods.com/assets/img/og.jpg?v=1
layout: provider
modified: '2026-12-23'
name: Planet A Foods
nav: Providers
network: true
overview: Planet A Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food Ingredients, Fermentation, Sustainability, Climate-Resilience, and Cocoa Alternatives.
random_paper: 10
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Planet A Foods Domain Security
  slug: planet-a-foods-domain-security
  summary_line: TLSv1.3
slug: planet-a-foods
tags:
- Food Ingredients
- Fermentation
- Sustainability
- Climate-Resilience
- Cocoa Alternatives
- Coffee Alternatives
- Specialty Fats
website: https://www.planet-a-foods.com/
---
