---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dog API Agentic Access
  operation_count: 24
  slug: dog-api-agentic-access
  summary_line: 24 operations
api_count: 3
apis:
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  conformant_ops: 4
  description: List and look up master breeds and their sub-breeds.
  name: Dog API Breeds API
  slug: dog-api-breeds-api
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  conformant_ops: 1
  description: Fetch random or breed-specific dog images (with optional alt text).
  name: Dog API Images API
  slug: dog-api-images-api
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  description: Look up free-text breed information where available.
  name: Dog API Info API
  slug: dog-api-info-api
artifact_total: 43
collections:
- collection_type: open
  name: Dog Breeds API
  slug: open-dog-api-breeds-api
- collection_type: open
  name: Dog Breeds Images API
  slug: open-dog-api-images-api
- collection_type: open
  name: Dog Breeds Info API
  slug: open-dog-api-info-api
- collection_type: open
  name: Dog API
  slug: open-dog-api
common:
- group: commercial
  href: https://artifacts.apis.io/dog-api/plans/dog-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dog-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dog-api/rate-limits/dog-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dog-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dog-api/finops/dog-api-finops.yml
  title: ''
  type: FinOps
  url: finops/dog-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/dog-api/agentic-access/dog-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dog-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dog-api/security/dog-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dog-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dog.ceo
- group: docs
  title: ''
  type: Documentation
  url: https://dog.ceo/dog-api/documentation
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ElliottLandsborough/dog-ceo-api
- group: commercial
  title: ''
  type: License
  url: https://opensource.org/licenses/MIT
- group: build
  title: MCP Server (Community)
  type: Tools
  url: https://github.com/JithunMethusahan/dog-api-mcp-community
- group: build
  title: p5.js Example
  type: CodeExamples
  url: https://editor.p5js.org/codingtrain/sketches/lQxT7PTKC
- group: build
  title: Vanilla JS Example
  type: CodeExamples
  url: https://codepen.io/elliottlan/pen/MNEWNx
- group: build
  title: jQuery Example
  type: CodeExamples
  url: https://codepen.io/elliottlan/pen/KOXKLG
- group: build
  title: Flutter Example
  type: CodeExamples
  url: https://github.com/LIVELUCKY/dogs
- group: build
  title: Node.js Example
  type: CodeExamples
  url: https://github.com/mrbrunelli/dog-time-decorator
created: '2024-11-14'
description: The internet's biggest collection of open-source dog pictures. Fetching over 20,000 dog images accessible by more than 120 breeds via a free, no-auth REST API returning JSON. Optional alt-text variants pair every image URL with descriptive text for accessibility.
examples:
- key_count: 2
  name: Breed Images
  slug: breed-images
- key_count: 2
  name: Dog API Alt Image Example
  slug: dog-api-alt-image-example
- key_count: 2
  name: Dog API Alt Image List Response Example
  slug: dog-api-alt-image-list-response-example
- key_count: 2
  name: Dog API Breed List Response Example
  slug: dog-api-breed-list-response-example
- key_count: 3
  name: Dog API Error Response Example
  slug: dog-api-error-response-example
- key_count: 2
  name: Dog API Image List Response Example
  slug: dog-api-image-list-response-example
- key_count: 2
  name: Dog API Image Response Example
  slug: dog-api-image-response-example
- key_count: 2
  name: Dog API String List Response Example
  slug: dog-api-string-list-response-example
- key_count: 2
  name: Dog API String Response Example
  slug: dog-api-string-response-example
- key_count: 2
  name: List All Breeds
  slug: list-all-breeds
- key_count: 2
  name: Random Image
  slug: random-image
finops:
- has_sources: false
  method: generated
  name: Dog API Finops
  primary_unit: request
  service_category: API
  slug: dog-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dog-api.png
json_schemas:
- name: AltImageListResponse
  property_count: 2
  slug: dog-api-alt-image-list-response
- name: AltImage
  property_count: 2
  slug: dog-api-alt-image
- name: BreedListResponse
  property_count: 2
  slug: dog-api-breed-list-response
- name: ErrorResponse
  property_count: 3
  slug: dog-api-error-response
- name: ImageListResponse
  property_count: 2
  slug: dog-api-image-list-response
- name: ImageResponse
  property_count: 2
  slug: dog-api-image-response
- name: StringListResponse
  property_count: 2
  slug: dog-api-string-list-response
- name: StringResponse
  property_count: 2
  slug: dog-api-string-response
json_structures:
- name: Dog API Alt Image List Response Structure
  property_count: 2
  slug: dog-api-alt-image-list-response-structure
- name: Dog API Alt Image Structure
  property_count: 2
  slug: dog-api-alt-image-structure
- name: Dog API Breed List Response Structure
  property_count: 2
  slug: dog-api-breed-list-response-structure
- name: Dog API Error Response Structure
  property_count: 3
  slug: dog-api-error-response-structure
- name: Dog API Image List Response Structure
  property_count: 2
  slug: dog-api-image-list-response-structure
- name: Dog API Image Response Structure
  property_count: 2
  slug: dog-api-image-response-structure
- name: Dog API String List Response Structure
  property_count: 2
  slug: dog-api-string-list-response-structure
- name: Dog API String Response Structure
  property_count: 2
  slug: dog-api-string-response-structure
jsonld:
- class_count: 9
  name: Dog Api Context
  property_count: 4
  slug: dog-api-context
- class_count: 10
  name: Dog Api Context
  property_count: 0
  slug: dog-api
layout: provider
modified: '2026-05-30'
name: Dog API
nav: Providers
network: true
overview: 'Dog API is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Breeds API, Images API, and Info API. Tagged areas include Dogs, Image, Open Data, and Open Source.


  The Dog API catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Dog API''s developer surface includes documentation, GitHub presence, tooling, code examples, and 11 more developer resources.'
plans:
- name: Dog API Plans Pricing
  plan_count: 3
  slug: dog-api-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Dog API Rate Limits
  slug: dog-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dog API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dog-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Dog API API Rules
  rule_count: 34
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 19
  slug: dog-api-rules
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    base: 21.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 63.4
    catalog_earned_first_party: 0.0
    catalog_gap: 51.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 20.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dog-api/dog-api-2026-06-20T180122.png
security:
- kind: domain-security
  name: Dog API Domain Security
  slug: dog-api-domain-security
  summary_line: TLSv1.3
slug: dog-api
tags:
- Dogs
- Image
- Open Data
- Open Source
website: https://dog.ceo
---
