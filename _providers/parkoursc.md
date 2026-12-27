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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ParkourSC provides an AI‑powered decision intelligence platform for supply chains.
  name: ParkourSC API
  slug: parkoursc-api-2
- description: ParkourSC API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: ParkourSC API
  slug: parkoursc-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/parkoursc/rules/parkoursc-rules.yml
  title: ''
  type: Spectral
  url: rules/parkoursc-rules.yml
- group: design
  href: https://artifacts.apis.io/parkoursc/json-ld/parkoursc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parkoursc-context.jsonld
- group: design
  href: https://artifacts.apis.io/parkoursc/vocabulary/parkoursc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parkoursc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parkoursc/data-model/parkoursc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parkoursc-data-model.yml
- group: design
  href: https://artifacts.apis.io/parkoursc/conformance/parkoursc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parkoursc-conformance.yml
- group: other
  href: https://artifacts.apis.io/parkoursc/hosts/parkoursc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parkoursc-hosts.yml
- group: other
  href: https://artifacts.apis.io/parkoursc/vendors/parkoursc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parkoursc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parkoursc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parkoursc.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://prod.parkoursc.com/cloudos/login
- group: company
  title: ''
  type: Blog
  url: https://www.parkoursc.com/blog
- group: auth
  href: https://artifacts.apis.io/parkoursc/security/parkoursc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parkoursc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parkoursc.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite documentation pages.
  evidence:
  - status: 404
    url: https://api.parkoursc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: ParkourSC provides an AI‑powered decision intelligence platform for global supply chains, enabling real‑time demand signals, automated workflow orchestration, digital twin simulations, and predictive analytics across logistics, manufacturing, pharma, consumer goods and food & beverage industries. Their cloud‑based solution helps enterprises improve inventory performance, cold‑chain management, and overall supply‑chain resilience through data‑driven insights and automation.
image: https://www.parkoursc.com/wp-content/themes/parkour/img/fbThumb.jpg
json_schemas:
- name: PostApi2TokenRequest
  property_count: 2
  slug: parkoursc-post-api2-token-request
- name: PostApi2TokenResponse
  property_count: 2
  slug: parkoursc-post-api2-token-response
jsonld:
- class_count: 2
  name: Parkoursc Context
  property_count: 4
  slug: parkoursc-context
layout: provider
modified: '2026-12-18'
name: ParkourSC
nav: Providers
network: true
overview: 'ParkourSC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Artificial Intelligence, Logistics, Pharma, and Consumer Goods.


  The ParkourSC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ParkourSC''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: ParkourSC API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: parkoursc-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ParkourSC Domain Security
  slug: parkoursc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: parkoursc
tags:
- Supply Chain
- Artificial Intelligence
- Logistics
- Pharma
- Consumer Goods
website: https://www.parkoursc.com
---
