---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Studio Ghibli Agentic Access
  operation_count: 10
  slug: studio-ghibli-agentic-access
  summary_line: 10 operations
api_count: 5
apis:
- baseURL: https://ghibliapi.vercel.app
  baseurl_source: declared
  conformant_ops: 2
  description: Studio Ghibli theatrical films.
  name: Studio Ghibli Films API
  slug: studio-ghibli-films-api
- baseURL: https://ghibliapi.vercel.app
  baseurl_source: declared
  conformant_ops: 2
  description: Settings and places that appear in Studio Ghibli films.
  name: Studio Ghibli Locations API
  slug: studio-ghibli-locations-api
- baseURL: https://ghibliapi.vercel.app
  baseurl_source: declared
  conformant_ops: 2
  description: Characters that appear in Studio Ghibli films.
  name: Studio Ghibli People API
  slug: studio-ghibli-people-api
- baseURL: https://ghibliapi.vercel.app
  baseurl_source: declared
  conformant_ops: 2
  description: Species classifications of characters appearing in Studio Ghibli films.
  name: Studio Ghibli Species API
  slug: studio-ghibli-species-api
- baseURL: https://ghibliapi.vercel.app
  baseurl_source: declared
  conformant_ops: 2
  description: Vehicles featured in Studio Ghibli films.
  name: Studio Ghibli Vehicles API
  slug: studio-ghibli-vehicles-api
artifact_total: 52
collections:
- collection_type: open
  name: Studio Ghibli Films API
  slug: open-studio-ghibli-films-api
- collection_type: open
  name: Studio Ghibli Films Locations API
  slug: open-studio-ghibli-locations-api
- collection_type: open
  name: Studio Ghibli Films People API
  slug: open-studio-ghibli-people-api
- collection_type: open
  name: Studio Ghibli Films Species API
  slug: open-studio-ghibli-species-api
- collection_type: open
  name: Studio Ghibli Films Vehicles API
  slug: open-studio-ghibli-vehicles-api
- collection_type: open
  name: Studio Ghibli API
  slug: open-studio-ghibli
common:
- group: commercial
  href: https://artifacts.apis.io/studio-ghibli/plans/studio-ghibli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/studio-ghibli-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/studio-ghibli/rate-limits/studio-ghibli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/studio-ghibli-rate-limits.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/janaipakos/ghibliapi/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/janaipakos/ghibliapi/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/studio-ghibli/agentic-access/studio-ghibli-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/studio-ghibli-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/studio-ghibli/security/studio-ghibli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studio-ghibli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ghibliapi.vercel.app
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/janaipakos/ghibliapi
- group: commercial
  title: MIT
  type: License
  url: https://github.com/janaipakos/ghibliapi/blob/master/LICENSE
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/studio-ghibli/json-ld/studio-ghibli-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/studio-ghibli-context.jsonld
- group: design
  href: https://artifacts.apis.io/studio-ghibli/rules/studio-ghibli-rules.yml
  title: ''
  type: SpectralRules
  url: rules/studio-ghibli-rules.yml
- group: design
  href: https://artifacts.apis.io/studio-ghibli/vocabulary/studio-ghibli-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/studio-ghibli-vocabulary.yml
- group: build
  title: Elixir SDK (ghibli)
  type: SDKs
  url: https://github.com/sotojuan/ghibli
- group: build
  title: Go SDK (totoro)
  type: SDKs
  url: https://github.com/Rchristiani/totoro
- group: build
  title: GraphQL Wrapper (ghibliQL)
  type: SDKs
  url: https://github.com/kisscool-fr/ghibliql
- group: build
  title: R Client
  type: SDKs
  url: https://github.com/onertipaday/ghibliapi
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/Incognito/python_studio_ghibli_api_sdk
- group: build
  title: Swift (iOS) Example
  type: CodeExamples
  url: https://github.com/kxvn-lx/Ghibliii
- group: build
  title: Android Example
  type: CodeExamples
  url: https://github.com/txemasv/ghibli-films
- group: build
  title: Haskell Example
  type: CodeExamples
  url: https://github.com/janaipakos/ghibliapi-example
- group: build
  title: JavaScript Example (ghibli-fans)
  type: CodeExamples
  url: https://github.com/mazipan/ghibli-fans
- group: build
  title: JavaScript Example (sandbox)
  type: CodeExamples
  url: https://github.com/taniarascia/sandbox/tree/master/ghibli
created: '2026-05-28'
description: 'Studio Ghibli API — a community-built, unofficial, fan-made, MIT-licensed REST API that catalogs the people, places, and things found in the worlds of Studio Ghibli. Five resource collections (films, people, locations, species, vehicles) cross-link via canonical URLs. No authentication, no metering, no paid tier. Source: github.com/janaipakos/ghibliapi (archived 2022-12-02); canonical instance now at ghibliapi.vercel.app.'
examples:
- key_count: 4
  name: Studio Ghibli Getfilm Example
  slug: studio-ghibli-getfilm-example
- key_count: 4
  name: Studio Ghibli Getlocation Example
  slug: studio-ghibli-getlocation-example
- key_count: 4
  name: Studio Ghibli Getperson Example
  slug: studio-ghibli-getperson-example
- key_count: 4
  name: Studio Ghibli Getspecies Example
  slug: studio-ghibli-getspecies-example
- key_count: 4
  name: Studio Ghibli Getvehicle Example
  slug: studio-ghibli-getvehicle-example
- key_count: 5
  name: Studio Ghibli Listfilms Example
  slug: studio-ghibli-listfilms-example
- key_count: 5
  name: Studio Ghibli Listlocations Example
  slug: studio-ghibli-listlocations-example
- key_count: 5
  name: Studio Ghibli Listpeople Example
  slug: studio-ghibli-listpeople-example
- key_count: 5
  name: Studio Ghibli Listspecies Example
  slug: studio-ghibli-listspecies-example
- key_count: 4
  name: Studio Ghibli Listvehicles Example
  slug: studio-ghibli-listvehicles-example
features:
- description: Films, people, locations, species, and vehicles — each addressable as a paginated collection and as a single resource by UUID.
  name: Five Resource Collections
- description: Resources cross-link to related resources using canonical URLs, so consumers can walk the graph without join logic.
  name: Graph Traversal Via URLs
- description: Optional `fields=` query parameter returns only the named fields, reducing payload size.
  name: Field Projection
- description: Optional `limit=` query parameter (default 50, max 250) bounds list responses.
  name: Pagination
- description: Fully anonymous public API; no API key, no OAuth, no token.
  name: No Authentication
- description: The backing JSON Server implementation is open source and can be forked and self-hosted.
  name: MIT-Licensed Source
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/studio-ghibli.png
integrations:
- description: The API is implemented on top of typicode/json-server (https://github.com/typicode/json-server).
  name: JSON Server
- description: The documentation site is rendered with Redocly's ReDoc (https://github.com/Rebilly/ReDoc).
  name: ReDoc
- description: Film poster and banner images are served from image.tmdb.org.
  name: TMDB Image CDN
json_schemas:
- name: Studio Ghibli Film
  property_count: 17
  slug: studio-ghibli-film
- name: Studio Ghibli Location
  property_count: 8
  slug: studio-ghibli-location
- name: Studio Ghibli Person
  property_count: 9
  slug: studio-ghibli-person
- name: Studio Ghibli Species
  property_count: 8
  slug: studio-ghibli-species
- name: Studio Ghibli Vehicle
  property_count: 8
  slug: studio-ghibli-vehicle
json_structures:
- name: Studio Ghibli Film Structure
  property_count: 0
  slug: studio-ghibli-film-structure
- name: Studio Ghibli Location Structure
  property_count: 0
  slug: studio-ghibli-location-structure
- name: Studio Ghibli Person Structure
  property_count: 0
  slug: studio-ghibli-person-structure
- name: Studio Ghibli Species Structure
  property_count: 0
  slug: studio-ghibli-species-structure
- name: Studio Ghibli Vehicle Structure
  property_count: 0
  slug: studio-ghibli-vehicle-structure
jsonld:
- class_count: 0
  name: Studio Ghibli Context
  property_count: 33
  slug: studio-ghibli-context
layout: provider
modified: '2026-05-29'
name: Studio Ghibli
nav: Providers
network: true
overview: 'Studio Ghibli is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Films API, Locations API, People API, and 2 more. Tagged areas include Anime, Studio Ghibli, Film, Characters, and Species.


  The Studio Ghibli catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Studio Ghibli''s developer surface includes code examples and 22 more developer resources.'
plans:
- name: Studio Ghibli Plans Pricing
  plan_count: 1
  slug: studio-ghibli-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Studio Ghibli Rate Limits
  slug: studio-ghibli-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Studio Ghibli — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: studio-ghibli-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Studio Ghibli API Rules
  rule_count: 23
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 14
  slug: studio-ghibli-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 27.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 15
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 32.0
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/studio-ghibli/studio-ghibli-2026-06-20T194625.png
security:
- kind: domain-security
  name: Studio Ghibli Domain Security
  slug: studio-ghibli-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: studio-ghibli
solutions:
- description: Fork janaipakos/ghibliapi and deploy to Vercel, Render, Fly.io, or any Node host for guaranteed availability.
  name: Self-Hosted Fork
tags:
- Anime
- Studio Ghibli
- Film
- Characters
- Species
- Public APIs
- Open Source
- Read Only
use_cases:
- description: A safe, stable, no-auth API frequently used in front-end tutorials, REST workshops, and language-SDK demonstrations.
  name: Tutorial / Workshop Target
- description: Builders of Studio Ghibli fan sites can hydrate film/character/location detail pages directly from the API.
  name: Fan Sites and Discovery Apps
- description: Used by projects like ghibliQL to demonstrate wrapping a REST API in a GraphQL layer.
  name: GraphQL Wrapping Demos
- description: A self-contained, read-only domain that makes a good fixture for MCP server demos, tool-use examples, and agent walkthroughs.
  name: LLM / Agent Tooling Examples
website: https://ghibliapi.vercel.app
---
