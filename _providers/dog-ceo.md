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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Dog CEO Agentic Access
  operation_count: 10
  slug: dog-ceo-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  description: Operations for fetching images from a specific breed
  name: Dog CEO Breed API
  slug: dog-ceo-breed-api
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for listing all available dog breeds
  name: Dog CEO Breeds API
  slug: dog-ceo-breeds-api
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  conformant_ops: 1
  description: Operations for fetching random dog images across all breeds
  name: Dog CEO Random API
  slug: dog-ceo-random-api
- baseURL: https://dog.ceo/api
  baseurl_source: declared
  description: Operations for fetching images from a specific sub-breed
  name: Dog CEO Sub-Breed API
  slug: dog-ceo-sub-breed-api
artifact_total: 23
collections:
- collection_type: open
  name: Dog CEO Breed API
  slug: open-dog-ceo-breed-api
- collection_type: open
  name: Dog CEO Breed Breeds API
  slug: open-dog-ceo-breeds-api
- collection_type: open
  name: Dog CEO Breed Random API
  slug: open-dog-ceo-random-api
- collection_type: open
  name: Dog CEO Breed Sub-Breed API
  slug: open-dog-ceo-sub-breed-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ElliottLandsborough/dog-ceo-api/issues
- group: agent
  href: https://artifacts.apis.io/dog-ceo/agentic-access/dog-ceo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dog-ceo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dog-ceo/security/dog-ceo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dog-ceo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dog.ceo/dog-api/
- group: docs
  title: ''
  type: Documentation
  url: https://dog.ceo/dog-api/documentation/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ElliottLandsborough
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/ElliottLandsborough/dog-ceo-api
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/jigsawpieces/dog-api-images
- group: company
  title: ''
  type: Blog
  url: https://dog.ceo/dog-api/about
- group: commercial
  title: ''
  type: Pricing
  url: https://dog.ceo/dog-api/about
- group: other
  title: ''
  type: X
  url: https://x.com/dog__CEO
- group: commercial
  href: https://artifacts.apis.io/dog-ceo/plans/dog-ceo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dog-ceo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dog-ceo/rate-limits/dog-ceo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dog-ceo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dog-ceo/finops/dog-ceo-finops.yml
  title: ''
  type: FinOps
  url: finops/dog-ceo-finops.yml
created: '2026-06-13'
description: Free REST API providing random dog images organized by breed and sub-breed from 120+ breeds. Backed by the Stanford Dogs Dataset and community-contributed photos, Dog CEO is widely used for learning HTTP concepts, API integration practice, and building dog-related applications. No authentication or API key is required. All endpoints return JSON with image URLs served via Vultr CDN. Open-source under the MIT license and community-funded via voluntary donations.
examples:
- key_count: 2
  name: Breed Images
  slug: breed-images
- key_count: 2
  name: Breeds List All
  slug: breeds-list-all
- key_count: 2
  name: Random Image
  slug: random-image
- key_count: 2
  name: Random Images Multiple
  slug: random-images-multiple
- key_count: 2
  name: Sub Breeds List
  slug: sub-breeds-list
finops:
- has_sources: false
  method: generated
  name: Dog CEO Finops
  primary_unit: ''
  service_category: ''
  slug: dog-ceo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dog-ceo.png
json_schemas:
- name: Dog CEO API Breeds List Response
  property_count: 2
  slug: breeds-list-response
- name: Dog CEO API Image Response
  property_count: 2
  slug: dog-image-response
- name: Dog CEO API Multiple Images Response
  property_count: 2
  slug: dog-images-list-response
jsonld:
- class_count: 5
  name: Dog Ceo Context
  property_count: 5
  slug: dog-ceo-context
layout: provider
modified: '2026-06-13'
name: Dog CEO
nav: Providers
network: true
overview: 'Dog CEO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Breed API, Breeds API, Random API, and 1 more. Tagged areas include Dogs, Image, Animals, Open Source, and Machine Learning.


  The Dog CEO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dog CEO''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Dog CEO Plans Pricing
  plan_count: 1
  slug: dog-ceo-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Dog CEO Rate Limits
  slug: dog-ceo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Dog CEO — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: dog-ceo-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 18.4
      score: 5.3
      weight: 0.15
    base: 28.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 57.8
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dog-ceo/dog-ceo-2026-06-20T180123.png
security:
- kind: domain-security
  name: Dog CEO Domain Security
  slug: dog-ceo-domain-security
  summary_line: TLSv1.3
slug: dog-ceo
tags:
- Dogs
- Image
- Animals
- Open Source
- Machine Learning
- Education
website: https://dog.ceo/dog-api/
---
