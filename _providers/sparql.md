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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: SPARQL Agentic Access
  operation_count: 10
  slug: sparql-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 2
apis:
- description: Standard SPARQL 1.1 Protocol HTTP endpoints for executing queries and updates against RDF datasets, plus the Graph Store HTTP Protocol for direct management of named graphs and the default graph, as d
  name: SPARQL Protocol API
  slug: sparql-protocol-api
- baseURL: https://dbpedia.org/sparql
  baseurl_source: declared
  conformant_ops: 1
  description: SPARQL query operation
  name: SPARQL Query API
  slug: sparql-query-api
- baseURL: https://dbpedia.org/sparql
  baseurl_source: declared
  conformant_ops: 1
  description: The Sparql API from SPARQL — 1 operation(s) for sparql.
  name: SPARQL API
  slug: sparql-sparql-api
- baseURL: https://dbpedia.org/sparql
  baseurl_source: declared
  description: The Sparql Graph API from SPARQL — 1 operation(s) for sparql graph.
  name: SPARQL Graph API
  slug: sparql-sparql-graph-api
- baseURL: https://dbpedia.org/sparql
  baseurl_source: declared
  description: The Sparql Update API from SPARQL — 1 operation(s) for sparql update.
  name: SPARQL Update API
  slug: sparql-sparql-update-api
- baseURL: https://dbpedia.org/sparql
  baseurl_source: declared
  description: SPARQL update operation
  name: SPARQL Update API
  slug: sparql-update-api
artifact_total: 18
collections:
- collection_type: open
  name: SPARQL 1.1 Protocol Query API
  slug: open-sparql-query-api
- collection_type: open
  name: 1.1 Protocol Query Sparql API
  slug: open-sparql-sparql-api
- collection_type: open
  name: SPARQL 1.1 Protocol Query Sparql Graph API
  slug: open-sparql-sparql-graph-api
- collection_type: open
  name: SPARQL 1.1 Protocol Query Sparql Update API
  slug: open-sparql-sparql-update-api
- collection_type: open
  name: SPARQL 1.1 Protocol Query Update API
  slug: open-sparql-update-api
- collection_type: open
  name: SPARQL 1.1 Protocol
  slug: open-sparql
common:
- group: commercial
  href: https://artifacts.apis.io/sparql/plans/sparql-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparql-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sparql/rate-limits/sparql-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sparql-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sparql/finops/sparql-finops.yml
  title: ''
  type: FinOps
  url: finops/sparql-finops.yml
- group: agent
  href: https://artifacts.apis.io/sparql/agentic-access/sparql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sparql-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sparql/security/sparql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparql-domain-security.yml
created: '2025'
description: SPARQL (SPARQL Protocol and RDF Query Language) is a W3C Recommendation that provides a standardized query language for retrieving and manipulating data stored in Resource Description Framework (RDF) format. It includes a protocol for submitting queries and updates over HTTP, a JSON results format for SELECT and ASK queries, and a Graph Store HTTP Protocol for managing RDF graphs.
finops:
- has_sources: false
  method: generated
  name: SPARQL Finops
  primary_unit: request
  service_category: API
  slug: sparql-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sparql.png
layout: provider
modified: '2026-09-16'
name: SPARQL
nav: Providers
network: true
overview: 'SPARQL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Query API, Graph API, and 4 more. Tagged areas include Linked Data, Query Language, RDF, Semantic Web, and SPARQL.


  The SPARQL catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: SPARQL Plans Pricing
  plan_count: 3
  slug: sparql-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: SPARQL Rate Limits
  slug: sparql-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SPARQL API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: sparql-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 24.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.5
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 7.1
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sparql/sparql-2026-06-20T194246.png
security:
- kind: domain-security
  name: SPARQL Domain Security
  slug: sparql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparql
tags:
- Linked Data
- Query Language
- RDF
- Semantic Web
- SPARQL
- W3C
website: https://www.w3.org/TR/sparql11-overview/
---
