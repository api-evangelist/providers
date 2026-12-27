---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: TigerGraph Agentic Access
  operation_count: 22
  slug: tigergraph-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: http://localhost:9000/restpp
  baseurl_source: declared
  description: The Authentication API from TigerGraph — 1 operation(s) for authentication.
  name: TigerGraph Authentication API
  slug: tigergraph-authentication-api
- baseURL: http://localhost:9000/restpp
  baseurl_source: declared
  description: The Data API from TigerGraph — 5 operation(s) for data.
  name: TigerGraph Data API
  slug: tigergraph-data-api
- baseURL: http://localhost:9000/restpp
  baseurl_source: declared
  description: The Query API from TigerGraph — 4 operation(s) for query.
  name: TigerGraph Query API
  slug: tigergraph-query-api
- baseURL: http://localhost:9000/restpp
  baseurl_source: declared
  description: The Schema API from TigerGraph — 3 operation(s) for schema.
  name: TigerGraph Schema API
  slug: tigergraph-schema-api
- baseURL: http://localhost:9000/restpp
  baseurl_source: declared
  description: The System API from TigerGraph — 4 operation(s) for system.
  name: TigerGraph System API
  slug: tigergraph-system-api
artifact_total: 19
collections:
- collection_type: open
  name: TigerGraph REST++ Authentication API
  slug: open-tigergraph-authentication-api
- collection_type: open
  name: TigerGraph REST++ Authentication Data API
  slug: open-tigergraph-data-api
- collection_type: open
  name: TigerGraph REST++ Authentication Query API
  slug: open-tigergraph-query-api
- collection_type: open
  name: TigerGraph REST++ Authentication Schema API
  slug: open-tigergraph-schema-api
- collection_type: open
  name: TigerGraph REST++ Authentication System API
  slug: open-tigergraph-system-api
- collection_type: open
  name: TigerGraph REST++ API
  slug: open-tigergraph
common:
- group: agent
  href: https://artifacts.apis.io/tigergraph/agentic-access/tigergraph-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tigergraph-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tigergraph/security/tigergraph-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tigergraph-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tigergraph/security/tigergraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigergraph-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tigergraph/authentication/tigergraph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tigergraph-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tigergraph
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tigergraph
- group: company
  title: ''
  type: Website
  url: https://www.tigergraph.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tigergraph.com
- group: commercial
  href: https://artifacts.apis.io/tigergraph/plans/tigergraph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tigergraph-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tigergraph/rate-limits/tigergraph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tigergraph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tigergraph/finops/tigergraph-finops.yml
  title: ''
  type: FinOps
  url: finops/tigergraph-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tigergraph.com/blog/
- group: other
  href: https://artifacts.apis.io/tigergraph/compliance/tigergraph-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tigergraph-compliance.yml
created: '2026-06-20'
description: TigerGraph is a distributed, native parallel graph database and analytics platform. Its database server exposes a built-in REST++ API for reading and writing vertices and edges, running installed GSQL queries, managing schema, and issuing authentication tokens, alongside the GSQL server and the fully managed TigerGraph Savanna (Cloud) service.
finops:
- has_sources: true
  method: generated
  name: TigerGraph Finops
  primary_unit: ''
  service_category: Databases
  slug: tigergraph-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tigergraph.png
layout: provider
modified: '2026-06-20'
name: TigerGraph
nav: Providers
network: true
overview: 'TigerGraph publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Data API, Query API, and 2 more. Tagged areas include Graph Database, Analytics, GSQL, REST++, and Graph Analytics.


  The TigerGraph catalog on APIs.io includes 1 Spectral governance ruleset.


  TigerGraph''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: TigerGraph Plans Pricing
  plan_count: 3
  slug: tigergraph-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: TigerGraph Rate Limits
  slug: tigergraph-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TigerGraph API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: tigergraph-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 48.1
    developer_ergonomics: 31.4
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 33.5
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/tigergraph/tigergraph-2026-06-20T195352.png
security:
- kind: authentication
  name: TigerGraph Authentication
  slug: tigergraph-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TigerGraph Domain Security
  slug: tigergraph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TigerGraph Trust Center
  slug: tigergraph-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: tigergraph
tags:
- Graph Database
- Analytics
- GSQL
- REST++
- Graph Analytics
website: https://www.tigergraph.com
---
