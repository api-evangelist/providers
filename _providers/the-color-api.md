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
    operation_distinctiveness: na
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
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Color API Agentic Access
  operation_count: 2
  slug: the-color-api-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.thecolorapi.com
  baseurl_source: spec
  conformant_ops: 0
  description: Retrieve color information and format conversions for any color input.
  name: The Color API Colors API
  slug: the-color-api-colors-api
- baseURL: https://www.thecolorapi.com
  baseurl_source: spec
  conformant_ops: 1
  description: Generate harmonious color palettes from a seed color using color theory.
  name: The Color API Schemes API
  slug: the-color-api-schemes-api
artifact_total: 17
collections:
- collection_type: open
  name: The Color Colors API
  slug: open-the-color-api-colors-api
- collection_type: open
  name: The Color Colors Schemes API
  slug: open-the-color-api-schemes-api
- collection_type: open
  name: The Color API
  slug: open-the-color-api
common:
- group: commercial
  href: https://artifacts.apis.io/the-color-api/plans/the-color-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-color-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-color-api/rate-limits/the-color-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-color-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-color-api/finops/the-color-api-finops.yml
  title: ''
  type: FinOps
  url: finops/the-color-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/the-color-api/agentic-access/the-color-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-color-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-color-api/security/the-color-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-color-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecolorapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thecolorapi.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joshbeckman
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/the-color-api/refs/heads/main/openapi/the-color-api-openapi.yml
created: '2025-02-12'
description: Pass in any valid color and get conversion into any other format, the name of the color, placeholder images and a multitude of schemes.
examples:
- key_count: 2
  name: The Color API Getcolorinfo Example
  slug: the-color-api-getColorInfo-example
- key_count: 2
  name: The Color API Getcolorscheme Example
  slug: the-color-api-getColorScheme-example
finops:
- has_sources: false
  method: generated
  name: The Color API Finops
  primary_unit: request
  service_category: API
  slug: the-color-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-color-api.png
json_schemas:
- name: Color API Color Object
  property_count: 10
  slug: the-color-api-color
json_structures:
- name: The Color API Scheme Response Structure
  property_count: 0
  slug: the-color-api-scheme-response-structure
jsonld:
- class_count: 0
  name: The Color Api Context
  property_count: 26
  slug: the-color-api-context
layout: provider
modified: '2026-05-19'
name: The Color API
nav: Providers
network: true
overview: 'The Color API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Colors API and Schemes API. Tagged areas include Colors, Design, and Developer Tools.


  The The Color API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Color API''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: The Color API Plans Pricing
  plan_count: 3
  slug: the-color-api-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: The Color API Rate Limits
  slug: the-color-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Color API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: the-color-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: The Color API API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: the-color-api-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.6
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 11.9
  previous_composite: 23.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/the-color-api/the-color-api-2026-06-20T195217.png
security:
- kind: domain-security
  name: The Color API Domain Security
  slug: the-color-api-domain-security
  summary_line: TLSv1.3
slug: the-color-api
tags:
- Colors
- Design
- Developer Tools
website: https://www.thecolorapi.com/
---
