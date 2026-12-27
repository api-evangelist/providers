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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reference resources and tooling for SOA governance, service registries, and enterprise service management. Includes patterns for service discovery, versioning, SLA management, and policy enforcement i
  name: SOA Governance and Registry
  slug: soa-governance
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/soa/plans/soa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soa/rate-limits/soa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soa/finops/soa-finops.yml
  title: ''
  type: FinOps
  url: finops/soa-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.w3.org/
- group: auth
  href: https://artifacts.apis.io/soa/security/soa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soa/security/soa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soa-domain-security.yml
- group: docs
  title: ''
  type: Reference Documentation
  url: https://en.wikipedia.org/wiki/Service-oriented_architecture
- group: docs
  title: ''
  type: W3C SOAP Specification
  url: https://www.w3.org/TR/soap12/
- group: docs
  title: ''
  type: W3C WSDL Specification
  url: https://www.w3.org/TR/wsdl20/
- group: docs
  title: ''
  type: OASIS SOA Reference Model
  url: https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=soa-rm
- group: design
  href: https://artifacts.apis.io/soa/json-ld/soa-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/soa-context.jsonld
- group: docs
  href: https://artifacts.apis.io/soa/json-schema/soa-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/soa-service-schema.json
- group: design
  href: https://artifacts.apis.io/soa/json-structure/soa-service-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/soa-service-structure.json
- group: design
  href: https://artifacts.apis.io/soa/vocabulary/soa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soa-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/soa/examples/soa-service-registry-example.json
  title: ''
  type: Examples
  url: examples/soa-service-registry-example.json
created: '2025'
description: Service-Oriented Architecture (SOA) is an architectural style for building software applications as a collection of loosely coupled, interoperable services. Each service encapsulates a specific business capability and communicates with others through well-defined interfaces, commonly using SOAP, REST, or messaging protocols. SOA enables enterprise integration, reusability, and flexibility across heterogeneous systems.
examples:
- key_count: 3
  name: SOA Service Registry Example
  slug: soa-service-registry-example
finops:
- has_sources: false
  method: generated
  name: SOA Finops
  primary_unit: request
  service_category: API
  slug: soa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soa.png
json_schemas:
- name: SOA Service
  property_count: 12
  slug: soa-service
json_structures:
- name: SOA Service Structure
  property_count: 0
  slug: soa-service-structure
jsonld:
- class_count: 28
  name: Soa Context
  property_count: 6
  slug: soa-context
layout: provider
modified: '2026-05-02'
name: SOA
nav: Providers
network: true
overview: 'SOA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SOA, Service-Oriented Architecture, Enterprise Integration, Web Services, and SOAP.


  The SOA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SOA''s developer surface includes code examples and 14 more developer resources.'
plans:
- name: SOA Plans Pricing
  plan_count: 3
  slug: soa-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: SOA Rate Limits
  slug: soa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SOA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: soa-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 20.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 20.5
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soa/soa-2026-06-20T194116.png
security:
- kind: domain-security
  name: SOA Domain Security
  slug: soa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SOA Vulnerability Disclosure
  slug: soa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: soa
tags:
- SOA
- Service-Oriented Architecture
- Enterprise Integration
- Web Services
- SOAP
- ESB
- Microservices
- API Design
- Developer Tools
website: https://www.w3.org/
---
