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
  name: Amiibo API Agentic Access
  operation_count: 7
  slug: amiibo-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://amiiboapi.org/api/
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints for retrieving Amiibo figure data
  name: Amiibo API Amiibo API
  slug: amiibo-amiibo-api
- baseURL: https://amiiboapi.org/api/
  baseurl_source: declared
  conformant_ops: 1
  description: API metadata endpoints
  name: Amiibo API Metadata API
  slug: amiibo-metadata-api
- baseURL: https://amiiboapi.org/api/
  baseurl_source: declared
  conformant_ops: 4
  description: Reference data endpoints for types, series, characters, and game series
  name: Amiibo API Reference API
  slug: amiibo-reference-api
artifact_total: 16
collections:
- collection_type: open
  name: Amiibo API
  slug: open-amiibo-amiibo-api
- collection_type: open
  name: Amiibo Metadata API
  slug: open-amiibo-metadata-api
- collection_type: open
  name: Amiibo Reference API
  slug: open-amiibo-reference-api
common:
- group: agent
  href: https://artifacts.apis.io/amiibo/agentic-access/amiibo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amiibo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amiibo/security/amiibo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amiibo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amiiboapi.org/
- group: docs
  title: ''
  type: Documentation
  url: https://amiiboapi.org/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/N3evin/AmiiboAPI
- group: commercial
  href: https://artifacts.apis.io/amiibo/plans/amiibo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amiibo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amiibo/rate-limits/amiibo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amiibo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amiibo/finops/amiibo-finops.yml
  title: ''
  type: FinOps
  url: finops/amiibo-finops.yml
created: '2026-06-13'
description: AmiiboAPI is a free RESTful API providing comprehensive data about Nintendo Amiibo figures, including character details, game series, amiibo series classifications, regional release dates, and compatible game information across 3DS, Wii U, and Nintendo Switch platforms. The API requires no authentication and supports filtering by name, character, game series, type, and hexadecimal identifiers.
examples:
- key_count: 1
  name: Amiibo API Example
  slug: amiibo-example
- key_count: 1
  name: Amiibo API Full Example
  slug: amiibo-full-example
- key_count: 4
  name: Reference Example
  slug: reference-example
finops:
- has_sources: false
  method: generated
  name: Amiibo API Finops
  primary_unit: ''
  service_category: ''
  slug: amiibo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amiibo.png
json_schemas:
- name: Amiibo API Schemas
  property_count: 0
  slug: amiibo
layout: provider
modified: '2026-06-13'
name: Amiibo API
nav: Providers
network: true
overview: 'Amiibo API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Amiibo API, Metadata API, and Reference API. Tagged areas include Nintendo, Amiibo, Gaming, Figures, and Characters.


  The Amiibo API catalog on APIs.io includes 1 Spectral governance ruleset.


  Amiibo API''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Amiibo API Plans Pricing
  plan_count: 1
  slug: amiibo-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Amiibo API Rate Limits
  slug: amiibo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Amiibo API — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: amiibo-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 25.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.7
    catalog_earned_first_party: 0.0
    catalog_gap: 65.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 56.4
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/amiibo/amiibo-2026-06-20T171931.png
security:
- kind: domain-security
  name: Amiibo API Domain Security
  slug: amiibo-domain-security
  summary_line: TLSv1.3
slug: amiibo
tags:
- Nintendo
- Amiibo
- Gaming
- Figures
- Characters
- Video Games
- REST
website: https://amiiboapi.org/
---
