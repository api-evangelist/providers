---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    operation_distinctiveness: distinct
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Random pictures of ducks
  name: RandomDuck
  slug: randomduck
- description: RandomDuck API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: RandomDuck API
  slug: randomduck-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/randomduck/rules/randomduck-rules.yml
  title: ''
  type: Spectral
  url: rules/randomduck-rules.yml
- group: design
  href: https://artifacts.apis.io/randomduck/json-ld/randomduck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/randomduck-context.jsonld
- group: design
  href: https://artifacts.apis.io/randomduck/vocabulary/randomduck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/randomduck-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/randomduck/data-model/randomduck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/randomduck-data-model.yml
- group: design
  href: https://artifacts.apis.io/randomduck/conformance/randomduck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/randomduck-conformance.yml
- group: other
  href: https://artifacts.apis.io/randomduck/hosts/randomduck-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/randomduck-hosts.yml
- group: other
  href: https://artifacts.apis.io/randomduck/vendors/randomduck-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/randomduck-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://random-d.uk/login
- group: auth
  href: https://artifacts.apis.io/randomduck/security/randomduck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/randomduck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://random-d.uk
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-23'
  detail: Documentation page at https://random-d.uk/api provides HTML but no machine-readable API spec.
  evidence:
  - status: 200
    url: https://random-d.uk/api
  - status: 404
    url: https://random-d.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Random Duck provides a simple API that returns random pictures of ducks. The service is publicly accessible and can be used for testing, prototyping, or adding a touch of whimsy to applications. Each request returns a URL to a duck image, with no authentication required, making it easy to integrate into any project. The API is lightweight, returning JSON metadata alongside the image link, and is maintained with a focus on reliability and fun.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/randomduck.png
json_schemas:
- name: PostAddRequest
  property_count: 1
  slug: randomduck-post-add-request
jsonld:
- class_count: 1
  name: Randomduck Context
  property_count: 1
  slug: randomduck-context
layout: provider
modified: '2026-05-28'
name: RandomDuck
nav: Providers
network: true
overview: 'RandomDuck is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Animals, Public APIs, Fun, Image, and Random.


  The RandomDuck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: RandomDuck API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: randomduck-rules
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 17.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.1
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/randomduck/randomduck-2026-06-20T192552.png
security:
- kind: domain-security
  name: RandomDuck Domain Security
  slug: randomduck-domain-security
  summary_line: TLSv1.3 · DMARC
slug: randomduck
tags:
- Animals
- Public APIs
- Fun
- Image
- Random
website: https://random-d.uk
---
