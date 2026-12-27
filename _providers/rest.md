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
api_count: 4
apis:
- description: 'Representational State Transfer (REST) is an architectural style originally defined by Roy Fielding. REST provides six guiding constraints: client-server separation, statelessness, cacheability, unifo'
  name: REST Architectural Style
  slug: rest-architectural-style
- description: The OpenAPI Specification (OAS) defines a standard, language-agnostic interface to RESTful APIs which allows both humans and computers to discover and understand capabilities of a service without acce
  name: OpenAPI Specification
  slug: openapi-specification
- description: RFC 9110 defines the semantics of the Hypertext Transfer Protocol (HTTP), the foundation of the World Wide Web and RESTful API communication, including methods, status codes, headers, and content nego
  name: HTTP Semantics
  slug: http-semantics
- description: JSON:API is a specification for how a client should request that resources be fetched or modified, and how a server should respond to those requests, built on top of REST principles with conventions f
  name: JSON:API
  slug: json-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/rest/plans/rest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rest/rate-limits/rest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rest/finops/rest-finops.yml
  title: ''
  type: FinOps
  url: finops/rest-finops.yml
- group: auth
  href: https://artifacts.apis.io/rest/security/rest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restfulapi.net
- group: docs
  title: ''
  type: Specification
  url: https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm
- group: other
  title: ''
  type: RFC
  url: https://www.rfc-editor.org/rfc/rfc9110
- group: docs
  title: ''
  type: OpenAPI
  url: https://spec.openapis.org/oas/latest.html
- group: learn
  title: ''
  type: Tutorials
  url: https://restfulapi.net/rest-api-tutorial/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/OAI/OpenAPI-Specification
- group: build
  title: ''
  type: Tooling
  url: https://openapi.tools
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rest/refs/heads/main/json-schema/rest-api-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rest/refs/heads/main/vocabulary/rest-vocabulary.yml
created: '2025-01-01'
description: REST (Representational State Transfer) is an architectural style for designing networked applications, defined by Roy Fielding in his 2000 doctoral dissertation. REST uses stateless communication, standard HTTP methods (GET, POST, PUT, DELETE, PATCH), and resource-oriented URLs to provide scalable, cacheable, and loosely coupled interfaces. It has become the dominant approach for building web APIs, forming the foundation of modern API design principles and tooling ecosystems.
finops:
- has_sources: false
  method: generated
  name: REST Finops
  primary_unit: request
  service_category: API
  slug: rest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rest.png
json_schemas:
- name: REST API
  property_count: 7
  slug: rest-api
json_structures:
- name: REST Architecture Structure
  property_count: 0
  slug: rest-architecture-structure
jsonld:
- class_count: 9
  name: Rest Context
  property_count: 5
  slug: rest-context
layout: provider
modified: '2026-05-02'
name: REST
nav: Providers
network: true
overview: 'REST is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Design, Architecture, Developer Tools, HTTP, and REST.


  The REST catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  REST''s developer surface includes GitHub presence and 12 more developer resources.'
plans:
- name: REST Plans Pricing
  plan_count: 3
  slug: rest-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: REST Rate Limits
  slug: rest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: REST — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rest-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rest/rest-2026-06-20T192958.png
security:
- kind: domain-security
  name: REST Domain Security
  slug: rest-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rest
tags:
- API Design
- Architecture
- Developer Tools
- HTTP
- REST
- RESTful
- Web Services
website: https://restfulapi.net
---
