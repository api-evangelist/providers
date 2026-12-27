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
api_count: 1
apis:
- description: ApiNotes generates interactive REST API documentation from OpenAPI or Swagger specifications with live endpoint testing, code examples in 10+ languages, and a shareable developer portal.
  name: ApiNotes
  slug: apinotes
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/apinotes/plans/apinotes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apinotes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apinotes/rate-limits/apinotes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apinotes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apinotes/finops/apinotes-finops.yml
  title: ''
  type: FinOps
  url: finops/apinotes-finops.yml
- group: auth
  href: https://artifacts.apis.io/apinotes/security/apinotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apinotes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apinotes.io/
- group: docs
  title: ''
  type: Documentation
  url: https://apinotes.io/
- group: company
  title: ''
  type: Blog
  url: https://apinotes.io/blog
created: '2026-03-27'
description: ApiNotes is an interactive API documentation tool that generates developer portals with live endpoint testing, code examples in multiple languages, and shareable documentation from OpenAPI and Swagger specifications.
examples:
- key_count: 9
  name: ApiNotes Documentation Example
  slug: apinotes-documentation-example
features:
- description: Generate interactive API documentation portals from OpenAPI or Swagger specifications with live endpoint testing.
  name: Interactive Documentation
- description: Automatically generate code examples in 10+ programming languages including curl, JavaScript, Python, Ruby, PHP, Java, and Go.
  name: Multi-Language Code Examples
- description: Share documentation portals with developers via a public URL without requiring authentication.
  name: Shareable Portals
- description: Test API endpoints directly from the documentation interface with real request/response inspection.
  name: Live Endpoint Testing
- description: Full support for OpenAPI 3.0, Swagger 2.0, and other API specification formats.
  name: OpenAPI Support
finops:
- has_sources: false
  method: generated
  name: ApiNotes Finops
  primary_unit: request
  service_category: API
  slug: apinotes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apinotes.png
json_schemas:
- name: ApiNotes Documentation
  property_count: 9
  slug: apinotes-documentation
json_structures:
- name: ApiNotes Documentation Structure
  property_count: 9
  slug: apinotes-documentation-structure
jsonld:
- class_count: 7
  name: Apinotes Context
  property_count: 3
  slug: apinotes-context
layout: provider
modified: '2026-04-19'
name: ApiNotes
nav: Providers
network: true
overview: 'ApiNotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Reference, Developer Portal, Developer Tools, Documentation, and Interactive.


  The ApiNotes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ApiNotes'' developer surface includes documentation, engineering blog, and 5 more developer resources.'
plans:
- name: ApiNotes Plans Pricing
  plan_count: 3
  slug: apinotes-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: ApiNotes Rate Limits
  slug: apinotes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ApiNotes — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: apinotes-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.66
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 21.3
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 17.7
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apinotes/apinotes-2026-06-20T172251.png
security:
- kind: domain-security
  name: ApiNotes Domain Security
  slug: apinotes-domain-security
  summary_line: TLSv1.3 · DMARC
slug: apinotes
tags:
- API Reference
- Developer Portal
- Developer Tools
- Documentation
- Interactive
- OpenAPI
use_cases:
- description: Quickly generate a developer portal from an existing OpenAPI specification for external or internal APIs.
  name: API Documentation Generation
- description: Accelerate developer onboarding with interactive documentation featuring live testing and code samples.
  name: Developer Onboarding
- description: Publish shareable API reference documentation without managing documentation infrastructure.
  name: API Reference Publishing
website: https://apinotes.io/
---
