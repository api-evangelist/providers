---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: opcreative-us Agentic Access
  operation_count: 14
  slug: opcreative-us-agentic-access
  summary_line: 14 operations · 10 acting
api_count: 1
apis:
- baseURL: https://opcreative.us/api/v1
  baseurl_source: declared
  description: The catalog API from opcreative-us — 1 operation(s) for catalog.
  name: opcreative-us Catalog API
  slug: opcreative-us-catalog-api
- baseURL: https://opcreative.us/api/v1
  baseurl_source: declared
  description: The me API from opcreative-us — 1 operation(s) for me.
  name: opcreative-us Me API
  slug: opcreative-us-me-api
- baseURL: https://opcreative.us/api/v1
  baseurl_source: declared
  description: The orders API from opcreative-us — 7 operation(s) for orders.
  name: opcreative-us Orders API
  slug: opcreative-us-orders-api
- baseURL: https://opcreative.us/api/v1
  baseurl_source: declared
  description: The products API from opcreative-us — 1 operation(s) for products.
  name: opcreative-us Products API
  slug: opcreative-us-products-api
- baseURL: https://opcreative.us/api/v1
  baseurl_source: declared
  description: The stations API from opcreative-us — 2 operation(s) for stations.
  name: opcreative-us Stations API
  slug: opcreative-us-stations-api
artifact_total: 11
asyncapis:
- description: ''
  name: Opcreative Us Webhooks
  slug: opcreative-us-webhooks
common:
- group: other
  href: https://artifacts.apis.io/opcreative-us/capabilities/opcreative-us-capability-edges.yml
  title: opcreative-us Business Capability Map
  type: CapabilityMap
  url: capabilities/opcreative-us-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opcreative-us/agentic-access/opcreative-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opcreative-us-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/rules/opcreative-us-rules.yml
  title: ''
  type: Spectral
  url: rules/opcreative-us-rules.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/json-ld/opcreative-us-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opcreative-us-context.jsonld
- group: design
  href: https://artifacts.apis.io/opcreative-us/vocabulary/opcreative-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opcreative-us-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/asyncapi/opcreative-us-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opcreative-us-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/data-model/opcreative-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opcreative-us-data-model.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/conventions/opcreative-us-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opcreative-us-conventions.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/conventions/opcreative-us-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opcreative-us-conventions.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/errors/opcreative-us-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opcreative-us-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opcreative-us/conformance/opcreative-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opcreative-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opcreative-us/well-known/opcreative-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opcreative-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/opcreative-us/hosts/opcreative-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opcreative-us-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/niyamvora
- group: auth
  href: https://artifacts.apis.io/opcreative-us/authentication/opcreative-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opcreative-us-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opcreative-us/security/opcreative-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opcreative-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opcreative.us/
created: '2026-11-19'
description: 'opcreative-us is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 1
  name: Opcreative Us Context
  property_count: 1
  slug: opcreative-us-context
layout: provider
modified: '2026-11-19'
name: opcreative-us
nav: Providers
network: true
overview: 'opcreative-us publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Me API, Orders API, and 2 more. Tagged areas include Company.


  The opcreative-us catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  opcreative-us'' developer surface includes authentication and 16 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: opcreative-us API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 3
  slug: opcreative-us-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 26.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.24
  coverage:
    artifact_dirs: 21
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: opcreative-us Authentication
  slug: opcreative-us-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: opcreative-us Domain Security
  slug: opcreative-us-domain-security
  summary_line: TLSv1.3
slug: opcreative-us
tags:
- Company
website: https://opcreative.us/
---
