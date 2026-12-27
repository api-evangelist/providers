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
- description: Data about all kinds of fruit
  name: Fruityvice
  slug: fruityvice
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fruityvice/hosts/fruityvice-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fruityvice-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fruityvice/security/fruityvice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fruityvice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fruityvice.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-21'
  detail: Documentation is provided as rendered HTML without a downloadable OpenAPI/Swagger spec.
  evidence:
  - status: 200
    url: https://fruityvice.com/doc/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Fruityvice provides a simple, fast, and free RESTful API delivering detailed information about a wide variety of fruits. Users can retrieve data such as nutritional facts, family, genus, and order, as well as discover new fruits. The service encourages community contributions to expand its dataset, making it a valuable resource for developers, educators, and fruit enthusiasts alike.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fruityvice.png
layout: provider
modified: '2026-05-28'
name: Fruityvice
nav: Providers
network: true
overview: Fruityvice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food and Beverage, Public APIs, Fruits, Nutrition, and Open Data.
random_paper: 18
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fruityvice/fruityvice-2026-06-20T181559.png
security:
- kind: domain-security
  name: Fruityvice Domain Security
  slug: fruityvice-domain-security
  summary_line: TLSv1.2 · DMARC
slug: fruityvice
tags:
- Food and Beverage
- Public APIs
- Fruits
- Nutrition
- Open Data
website: https://www.fruityvice.com
---
