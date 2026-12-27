---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- description: 'The authenticated service behind the Semios Hub grower application at hub.semios.com. The host is live and answers on HTTPS, but every anonymous path returns an application-level "Path not Found" and '
  name: Semios Hub API
  slug: semios-hub-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/semios/security/semios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semios.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.semios.com/
- group: operate
  title: ''
  type: Support
  url: https://semios.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/semiosBIO
- group: start
  title: ''
  type: Login
  url: https://hub.semios.com/login
- group: agent
  href: https://artifacts.apis.io/semios/llms/semios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semios-llms.txt
- group: commercial
  href: https://artifacts.apis.io/semios/plans/semios-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semios-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/semios/rate-limits/semios-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/semios-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/semios/lifecycle/semios-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/semios-lifecycle.yml
coverage:
  checked: '2026-08-26'
  detail: Semios runs a live production API host at hub-api.semios.com that answers every anonymous path with an application-level "Path not Found", and the only human entry point is the Semios Hub login at hub.semios.com - there is no developer portal, no API reference and no machine-readable contract anywhere on semios.com, so the Hub API is reachable only with an active grower tenant arranged through customer success or a partner agreement.
  evidence:
  - status: 404
    url: https://hub-api.semios.com/openapi.json
  - status: 404
    url: https://semios.com/developers/
  - status: 200
    url: https://hub.semios.com/login
  - status: 404
    url: https://semios.com/.well-known/api-catalog
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Semios (legally SemiosBio Technologies Inc., Vancouver, British Columbia, founded 2010 by Michael Gilbert) is a precision-agriculture company that operates a large in-canopy IoT sensor network for permanent crops - almonds, apples, cherries, citrus, grapes, pears, pistachios, stone fruit and walnuts. Its sensors report climate, soil moisture, insect trap counts and plant-stress readings on roughly ten-minute intervals, and its platform layers degree-day models, disease and frost risk models and machine learning on top of that feed to drive insect pest management (including variable-rate aerosol mating disruption), disease management, frost management, irrigation and water management, plant-stress monitoring, and alerting and reporting. Growers and agronomists consume it through the Semios Hub web and mobile applications, backed by the hub-api.semios.com service. Semios acquired Agworld, Altrac and Centricity, and in October 2024 the group unified those brands under the Almanac
  name, with Semios continuing as the sensing and crop-protection brand. Semios does not operate a public developer portal - the Hub API is customer and partner authenticated, and integrations such as the WiseConn irrigation integration are arranged directly.
image: https://semios.com/wp-content/uploads/2020/10/logo.svg
layout: provider
modified: '2026-08-26'
name: Semios
nav: Providers
network: true
overview: 'Semios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Precision Agriculture, Crop-Management, and Pest Management.


  Semios'' developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: Semios Plans Pricing
  plan_count: 0
  slug: semios-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Semios Rate Limits
  slug: semios-rate-limits
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/semios/semios-2026-09-02T154824.png
security:
- kind: domain-security
  name: Semios Domain Security
  slug: semios-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: semios
tags:
- Agriculture
- AgTech
- Precision Agriculture
- Crop-Management
- Pest Management
- IoT
- Sensors
- Irrigation
- Weather
- Canada
website: https://semios.com/
---
