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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'A model by Leonard Richardson that breaks down the maturity of a RESTful API into four levels: Level 0 (The Swamp of POX), Level 1 (Resources), Level 2 (HTTP Verbs), and Level 3 (Hypermedia Controls /'
  name: Richardson Maturity Model
  slug: richardson-maturity-model
- description: A specification for building APIs in JSON that standardizes resource representation, relationships, error handling, and metadata. Reduces over-fetching and under-fetching with sparse fieldsets and com
  name: JSON:API
  slug: json-api
- description: A simple format for including hypermedia links in JSON or XML API responses. HAL uses _links for links and _embedded for embedded resources, providing a consistent way to make REST APIs navigable.
  name: HAL - Hypertext Application Language
  slug: hal-specification
- description: The OpenAPI Specification (OAS) defines a standard, language-agnostic interface for HTTP APIs. OpenAPI 3.x is the most widely-used format for describing RESTful APIs, enabling documentation, code gene
  name: OpenAPI Specification
  slug: openapi-specification
- description: 'The IETF standard defining HTTP semantics: methods, status codes, header fields, content negotiation, authentication, and request/response message formats. The authoritative reference for RESTful HTTP'
  name: RFC 9110 - HTTP Semantics
  slug: http-rfc-9110
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/restful/plans/restful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restful/rate-limits/restful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/restful/finops/restful-finops.yml
  title: ''
  type: FinOps
  url: finops/restful-finops.yml
- group: auth
  href: https://artifacts.apis.io/restful/security/restful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restful-domain-security.yml
- group: other
  title: ''
  type: Roy Fielding REST Dissertation
  url: https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm
- group: build
  title: ''
  type: IANA HTTP Status Codes
  url: https://www.iana.org/assignments/http-status-codes/
- group: other
  title: ''
  type: IANA Link Relations
  url: https://www.iana.org/assignments/link-relations/
- group: other
  title: ''
  type: RFC 6570 URI Templates
  url: https://datatracker.ietf.org/doc/html/rfc6570
created: '2025-01-01'
description: 'Representational State Transfer (REST) is an architectural style for designing networked applications using stateless HTTP communication and uniform interfaces. RESTful describes systems and APIs that conform to the REST constraints: client-server separation, statelessness, cacheability, layered system, uniform interface, and (optionally) code-on-demand. This index covers the RESTful design paradigm including maturity models, API design patterns, documentation formats, and key reference implementations.'
finops:
- has_sources: false
  method: generated
  name: RESTful Finops
  primary_unit: request
  service_category: API
  slug: restful-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/restful.png
json_schemas:
- name: RESTful API Description
  property_count: 10
  slug: restful-api-description
json_structures:
- name: RESTful Api Description Structure
  property_count: 0
  slug: restful-api-description-structure
jsonld:
- class_count: 13
  name: Restful Context
  property_count: 7
  slug: restful-context
layout: provider
modified: '2026-05-02'
name: RESTful
nav: Providers
network: true
overview: 'RESTful is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Architecture, HTTP, and Web Services.


  The RESTful catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: RESTful Plans Pricing
  plan_count: 3
  slug: restful-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: RESTful Rate Limits
  slug: restful-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RESTful — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: restful-jsonschema-spectral-rules
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 7.1
  previous_composite: 12.2
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/restful/restful-2026-06-20T193020.png
security:
- kind: domain-security
  name: RESTful Domain Security
  slug: restful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: restful
tags:
- Architecture
- HTTP
- Web Services
---
