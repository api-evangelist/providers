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
    pagination_ratio: paginated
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GLEIF Agentic Access
  operation_count: 16
  slug: gleif-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://api.gleif.org/api/v1
  baseurl_source: declared
  description: Corporate ownership and relationship hierarchy data
  name: GLEIF Corporate Relationships API
  slug: gleif-corporate-relationships-api
- baseURL: https://api.gleif.org/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Operations on accredited LEI Issuers (Local Operating Units)
  name: GLEIF LEI Issuers API
  slug: gleif-lei-issuers-api
- baseURL: https://api.gleif.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Operations on Legal Entity Identifier records
  name: GLEIF LEI Records API
  slug: gleif-lei-records-api
- baseURL: https://api.gleif.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Reference data including entity legal forms and registration authorities
  name: GLEIF Reference Data API
  slug: gleif-reference-data-api
- baseURL: https://api.gleif.org/api/v1
  baseurl_source: declared
  description: Search and autocomplete operations
  name: GLEIF Search API
  slug: gleif-search-api
artifact_total: 20
collections:
- collection_type: open
  name: GLEIF LEI Corporate Relationships API
  slug: open-gleif-corporate-relationships-api
- collection_type: open
  name: GLEIF LEI Corporate Relationships LEI Issuers API
  slug: open-gleif-lei-issuers-api
- collection_type: open
  name: GLEIF LEI Corporate Relationships LEI Records API
  slug: open-gleif-lei-records-api
- collection_type: open
  name: GLEIF LEI Corporate Relationships Reference Data API
  slug: open-gleif-reference-data-api
- collection_type: open
  name: GLEIF LEI Corporate Relationships Search API
  slug: open-gleif-search-api
common:
- group: other
  href: https://artifacts.apis.io/gleif/capabilities/gleif-capability-edges.yml
  title: GLEIF Business Capability Map
  type: CapabilityMap
  url: capabilities/gleif-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gleif/agentic-access/gleif-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gleif-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gleif/security/gleif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gleif-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gleif.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.gleif.org/en/lei-data/gleif-api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/GLEIF-IT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/global-legal-entity-identifier-foundation-gleif-
- group: company
  title: ''
  type: Blog
  url: https://www.gleif.org/en/newsroom/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gleif.org/en/lei-data/access-and-use-lei-data
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gleif.org/en/about/gleif-services/daily-service-availability
- group: other
  title: ''
  type: X
  url: https://twitter.com/gleif
- group: commercial
  href: https://artifacts.apis.io/gleif/plans/gleif-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gleif-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gleif/rate-limits/gleif-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gleif-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gleif/finops/gleif-finops.yml
  title: ''
  type: FinOps
  url: finops/gleif-finops.yml
- group: design
  href: https://artifacts.apis.io/gleif/vocabulary/gleif-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gleif-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gleif/json-ld/gleif-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/gleif-context.jsonld
created: '2026-06-12'
description: The Global Legal Entity Identifier Foundation (GLEIF) provides a free, open REST API that gives developers access to the full LEI Data search engine functionality. The API supports filters, full-text and single-field searches of legal entity and ownership data, and fuzzy matching of relevant data fields such as entity names and addresses. In addition to LEI reference data, the API exposes reference data for LEI issuers, code lists, and mapped identifiers including BIC and ISIN codes. The API requires no authentication or registration, making LEI data freely accessible to any interested party for searching, validating, and retrieving legal entity identifiers and associated organizational reference data.
examples:
- key_count: 2
  name: GLEIF Lei Record Example
  slug: gleif-lei-record-example
- key_count: 3
  name: GLEIF Lei Records List Example
  slug: gleif-lei-records-list-example
finops:
- has_sources: false
  method: generated
  name: GLEIF Finops
  primary_unit: ''
  service_category: ''
  slug: gleif-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gleif.png
json_schemas:
- name: GLEIF LEI Record
  property_count: 5
  slug: gleif-lei-record
jsonld:
- class_count: 0
  name: Gleif Context
  property_count: 50
  slug: gleif-context
layout: provider
modified: '2026-06-12'
name: GLEIF
nav: Providers
network: true
overview: 'GLEIF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Corporate Relationships API, LEI Issuers API, LEI Records API, and 2 more. Tagged areas include Legal Entity Identifier, LEI, vLEI, Financial Data, and Corporate Identity.


  The GLEIF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GLEIF''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: GLEIF Plans Pricing
  plan_count: 1
  slug: gleif-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: GLEIF Rate Limits
  slug: gleif-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: GLEIF — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: gleif-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 34.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 67.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gleif/gleif-2026-06-20T181909.png
security:
- kind: domain-security
  name: GLEIF Domain Security
  slug: gleif-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: gleif
tags:
- Legal Entity Identifier
- LEI
- vLEI
- Financial Data
- Corporate Identity
- Entity Verification
- Reference Data
- Open Data
website: https://www.gleif.org
---
