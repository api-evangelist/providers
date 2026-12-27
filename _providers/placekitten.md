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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PlaceKitten Agentic Access
  operation_count: 2
  slug: placekitten-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://placekitten.com
  baseurl_source: spec
  description: Placeholder image retrieval
  name: PlaceKitten Image API
  slug: placekitten-image-api
artifact_total: 14
collections:
- collection_type: open
  name: PlaceKitten Image API
  slug: open-placekitten-image-api
- collection_type: open
  name: PlaceKitten
  slug: open-placekitten
common:
- group: agent
  href: https://artifacts.apis.io/placekitten/agentic-access/placekitten-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placekitten-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/placekitten/security/placekitten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placekitten-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://placekitten.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: other
  title: ''
  type: Archive
  url: https://web.archive.org/web/*/placekitten.com
created: '2026-05-28'
description: 'Placeholder kitten image service. Free, no-auth REST contract: /{width}/{height} for color, /g/{width}/{height} for grayscale. Created by Mark James, inspired by placehold.it.'
examples:
- key_count: 4
  name: PlaceKitten Getgrayscalekittenimage Example
  slug: placekitten-getGrayscaleKittenImage-example
- key_count: 4
  name: PlaceKitten Getkittenimage Example
  slug: placekitten-getKittenImage-example
- key_count: 3
  name: PlaceKitten Html Embed Example
  slug: placekitten-html-embed-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/placekitten.png
json_schemas:
- name: PlaceKittenImageRequest
  property_count: 3
  slug: placekitten-image-request
- name: PlaceKittenImageResponse
  property_count: 5
  slug: placekitten-image-response
json_structures:
- name: PlaceKitten Image Request Structure
  property_count: 0
  slug: placekitten-image-request-structure
jsonld:
- class_count: 2
  name: Placekitten Context
  property_count: 6
  slug: placekitten-context
layout: provider
modified: '2026-05-30'
name: PlaceKitten
nav: Providers
network: true
overview: 'PlaceKitten publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Image API. Tagged areas include Animals, Public APIs, Placeholder, Image, and Deprecated.


  The PlaceKitten catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PlaceKitten — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: placekitten-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: PlaceKitten API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: placekitten-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 25.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 66.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 24.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/placekitten/placekitten-2026-10-11T191932.png
security:
- kind: domain-security
  name: PlaceKitten Domain Security
  slug: placekitten-domain-security
  summary_line: TLSv1.3
slug: placekitten
tags:
- Animals
- Public APIs
- Placeholder
- Image
- Deprecated
website: https://placekitten.com/
---
