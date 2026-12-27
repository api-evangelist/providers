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
    markdown_negotiation: true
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Requests is a simple and elegant HTTP library for Python, designed for human beings. It provides a clean, human-friendly API for all standard HTTP methods with automatic content handling, authenticati
  name: Requests
  slug: requests
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/requests/plans/requests-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/requests-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/requests/rate-limits/requests-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/requests-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/requests/finops/requests-finops.yml
  title: ''
  type: FinOps
  url: finops/requests-finops.yml
- group: auth
  href: https://artifacts.apis.io/requests/security/requests-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/requests-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://requests.readthedocs.io
- group: docs
  title: ''
  type: Documentation
  url: https://requests.readthedocs.io/en/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/psf/requests
- group: other
  title: Requests on PyPI
  type: PyPI
  url: https://pypi.org/project/requests/
- group: docs
  title: Requests Request Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/json-schema/requests-request-schema.json
- group: docs
  title: Requests Response Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/json-schema/requests-response-schema.json
- group: design
  title: Requests Response Structure
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/json-structure/requests-response-structure.json
- group: design
  title: Requests JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/json-ld/requests-context.jsonld
- group: build
  title: GET Request Example
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/examples/requests-get-example.json
- group: build
  title: POST Request Example
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/examples/requests-post-example.json
- group: design
  title: Requests Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/requests/refs/heads/main/vocabulary/requests-vocabulary.yml
- group: operate
  title: Requests Changelog
  type: ChangeLog
  url: https://requests.readthedocs.io/en/latest/community/updates/
created: '2026-03-27'
description: 'Requests is a simple and elegant HTTP library for Python, designed for human beings. Published under the Apache2 license by the Python Software Foundation (PSF), it is one of the most downloaded Python packages with approximately 300 million weekly downloads and over 4 million dependent repositories. Requests abstracts urllib3 to provide idiomatic HTTP method functions (get, post, put, patch, delete, head, options), persistent Sessions with connection pooling, automatic content decompression, TLS/SSL verification, Basic and Digest authentication, cookie persistence, streaming downloads, multipart file uploads, SOCKS proxy support, and configurable timeouts. Current stable version: 2.33.1 (March 2026). Supports Python 3.10+.'
examples:
- key_count: 3
  name: Requests Get Example
  slug: requests-get-example
- key_count: 3
  name: Requests Post Example
  slug: requests-post-example
finops:
- has_sources: false
  method: generated
  name: Requests Finops
  primary_unit: request
  service_category: API
  slug: requests-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/requests.png
json_schemas:
- name: Requests Request
  property_count: 15
  slug: requests-request
- name: Requests Response
  property_count: 13
  slug: requests-response
json_structures:
- name: Requests Response Structure
  property_count: 0
  slug: requests-response-structure
jsonld:
- class_count: 13
  name: Requests Context
  property_count: 12
  slug: requests-context
layout: provider
modified: '2026-05-02'
name: Requests
nav: Providers
network: true
overview: 'Requests is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clients, HTTP Client, HTTP Library, Open Source, and Python.


  The Requests catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Requests'' developer surface includes documentation, code examples, changelog, and 13 more developer resources.'
plans:
- name: Requests Plans Pricing
  plan_count: 3
  slug: requests-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Requests Rate Limits
  slug: requests-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Requests — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: requests-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 25.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 25.2
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 23.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/requests/requests-2026-06-20T192923.png
security:
- kind: domain-security
  name: Requests Domain Security
  slug: requests-domain-security
  summary_line: TLSv1.3 · HSTS
slug: requests
tags:
- Clients
- HTTP Client
- HTTP Library
- Open Source
- Python
- Python Software Foundation
website: https://requests.readthedocs.io
---
