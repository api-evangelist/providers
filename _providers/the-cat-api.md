---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: The Cat API Agentic Access
  operation_count: 17
  slug: the-cat-api-agentic-access
  summary_line: 17 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.thecatapi.com/v1
  baseurl_source: declared
  description: List, search, and retrieve cat breed information.
  name: The Cat API Breeds API
  slug: the-cat-api-breeds-api
- baseURL: https://api.thecatapi.com/v1
  baseurl_source: declared
  description: Retrieve available image categories.
  name: The Cat API Categories API
  slug: the-cat-api-categories-api
- baseURL: https://api.thecatapi.com/v1
  baseurl_source: declared
  description: Manage user favourite cat images.
  name: The Cat API Favourites API
  slug: the-cat-api-favourites-api
- baseURL: https://api.thecatapi.com/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Search, upload, retrieve, and delete cat images.
  name: The Cat API Images API
  slug: the-cat-api-images-api
- baseURL: https://api.thecatapi.com/v1
  baseurl_source: declared
  description: Cast and manage votes on cat images.
  name: The Cat API Votes API
  slug: the-cat-api-votes-api
artifact_total: 26
collections:
- collection_type: open
  name: The Cat Breeds API
  slug: open-the-cat-api-breeds-api
- collection_type: open
  name: The Cat Breeds Categories API
  slug: open-the-cat-api-categories-api
- collection_type: open
  name: The Cat Breeds Favourites API
  slug: open-the-cat-api-favourites-api
- collection_type: open
  name: The Cat Breeds Images API
  slug: open-the-cat-api-images-api
- collection_type: open
  name: The Cat Breeds Votes API
  slug: open-the-cat-api-votes-api
- collection_type: open
  name: The Cat API
  slug: open-the-cat-api
common:
- group: commercial
  href: https://artifacts.apis.io/the-cat-api/plans/the-cat-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-cat-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-cat-api/rate-limits/the-cat-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-cat-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-cat-api/finops/the-cat-api-finops.yml
  title: ''
  type: FinOps
  url: finops/the-cat-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/the-cat-api/agentic-access/the-cat-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-cat-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-cat-api/security/the-cat-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-cat-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/the-cat-api/authentication/the-cat-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-cat-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://thecatapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.thecatapi.com/
- group: start
  title: ''
  type: Signup
  url: https://account.thecatapi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thatapicompany
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/the-cat-api/refs/heads/main/openapi/the-cat-api-openapi.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://thecatapi.com/pricing
created: '2025-01-07'
description: An open, free, read and write API all about cats. Access thousands of cat images, vote, favorite, and explore breed information.
examples:
- key_count: 2
  name: The Cat API Createvote Example
  slug: the-cat-api-createVote-example
- key_count: 2
  name: The Cat API Listbreeds Example
  slug: the-cat-api-listBreeds-example
- key_count: 2
  name: The Cat API Searchimages Example
  slug: the-cat-api-searchImages-example
finops:
- has_sources: false
  method: generated
  name: The Cat API Finops
  primary_unit: request
  service_category: API
  slug: the-cat-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-cat-api.png
json_schemas:
- name: Cat API Breed
  property_count: 26
  slug: the-cat-api-breed
- name: Cat API Image
  property_count: 6
  slug: the-cat-api-image
json_structures:
- name: The Cat API Image Search Structure
  property_count: 0
  slug: the-cat-api-image-search-structure
jsonld:
- class_count: 3
  name: The Cat Api Context
  property_count: 21
  slug: the-cat-api-context
layout: provider
modified: '2026-05-19'
name: The Cat API
nav: Providers
network: true
overview: 'The Cat API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Breeds API, Categories API, Favourites API, and 2 more. Tagged areas include Animals, Cats, Image, and Media.


  The The Cat API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Cat API''s developer surface includes authentication, documentation, signup flow, pricing, and 8 more developer resources.'
plans:
- name: The Cat API Plans Pricing
  plan_count: 3
  slug: the-cat-api-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: The Cat API Rate Limits
  slug: the-cat-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Cat API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: the-cat-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: The Cat API API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: the-cat-api-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/the-cat-api/the-cat-api-2026-06-20T195216.png
security:
- kind: authentication
  name: The Cat API Authentication
  slug: the-cat-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Cat API Domain Security
  slug: the-cat-api-domain-security
  summary_line: TLSv1.3
slug: the-cat-api
tags:
- Animals
- Cats
- Image
- Media
website: https://thecatapi.com/
---
