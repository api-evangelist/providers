---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stad Gent Agentic Access
  operation_count: 16
  slug: stad-gent-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://data.stad.gent/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 2
  description: API to enumerate datasets
  name: Stad Gent Catalog API
  slug: stad-gent-catalog-api
- baseURL: https://data.stad.gent/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 2
  description: API to work on records
  name: Stad Gent Dataset API
  slug: stad-gent-dataset-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/stad-gent/capabilities/stad-gent-capability-edges.yml
  title: Stad Gent Business Capability Map
  type: CapabilityMap
  url: capabilities/stad-gent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stad-gent/agentic-access/stad-gent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stad-gent-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stad-gent/rate-limits/stad-gent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stad-gent-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/stad-gent/rules/stad-gent-rules.yml
  title: ''
  type: Spectral
  url: rules/stad-gent-rules.yml
- group: design
  href: https://artifacts.apis.io/stad-gent/json-ld/stad-gent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stad-gent-context.jsonld
- group: design
  href: https://artifacts.apis.io/stad-gent/vocabulary/stad-gent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stad-gent-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stad-gent/data-model/stad-gent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stad-gent-data-model.yml
- group: design
  href: https://artifacts.apis.io/stad-gent/conventions/stad-gent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stad-gent-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stad-gent/security/stad-gent-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stad-gent-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/stad-gent/errors/stad-gent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stad-gent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stad-gent/conformance/stad-gent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stad-gent-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stad-gent/well-known/stad-gent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stad-gent-security.txt
- group: agent
  href: https://artifacts.apis.io/stad-gent/well-known/stad-gent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stad-gent-well-known.yml
- group: other
  href: https://artifacts.apis.io/stad-gent/hosts/stad-gent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stad-gent-hosts.yml
- group: auth
  href: https://artifacts.apis.io/stad-gent/authentication/stad-gent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stad-gent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stad-gent/security/stad-gent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stad-gent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stad-gent/security/stad-gent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stad-gent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.stad.gent
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.stad.gent/terms/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.stad.gent/terms/terms-and-conditions/
- group: docs
  title: ''
  type: Documentation
  url: https://data.stad.gent/api-console/explore/v2.1/
created: '2026-11-10'
description: Stad Gent (City of Ghent, Belgium) publishes its open data through the Open Data Portal at data.stad.gent, a tenant of the Opendatasoft (Huwise) platform holding about 316 datasets. The portal exposes the Opendatasoft Explore API v2.1 (dataset catalog search, records queries, facets and exports in CSV, Parquet, GPX, DCAT and more), described by an OpenAPI 3.0.3 document served from the city's own host, plus the legacy v1 datasets API.
json_schemas:
- name: attachment
  property_count: 2
  slug: stad-gent-attachment
- name: dataset
  property_count: 9
  slug: stad-gent-dataset
- name: datasets
  property_count: 3
  slug: stad-gent-datasets
- name: links
  property_count: 2
  slug: stad-gent-links
- name: record
  property_count: 4
  slug: stad-gent-record
- name: records
  property_count: 3
  slug: stad-gent-records
jsonld:
- class_count: 9
  name: Stad Gent Context
  property_count: 21
  slug: stad-gent-context
layout: provider
modified: '2026-11-10'
name: Stad Gent
nav: Providers
network: true
overview: 'Stad Gent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalog API and Dataset API. Tagged areas include Company, Government, Open Data, Belgium, and Smart City.


  The Stad Gent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stad Gent''s developer surface includes authentication, documentation, and 19 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 1
  name: Stad Gent Rate Limits
  slug: stad-gent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Stad Gent API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: stad-gent-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 13.3
      score: 34.3
      weight: 0.15
    base: 39.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.43
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Stad Gent Authentication
  slug: stad-gent-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stad Gent Domain Security
  slug: stad-gent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stad Gent Vulnerability Disclosure
  slug: stad-gent-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stad-gent
tags:
- Company
- Government
- Open Data
- Belgium
- Smart City
- Municipal
- Datasets
website: https://data.stad.gent
---
