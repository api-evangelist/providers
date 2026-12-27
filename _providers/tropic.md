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
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Tropic Agentic Access
  operation_count: 19
  slug: tropic-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.tropicapp.io/v1
  baseurl_source: declared
  description: Manage vendor contracts and contract lifecycle
  name: Tropic Contracts API
  slug: tropic-contracts-api
- baseURL: https://api.tropicapp.io/v1
  baseurl_source: declared
  description: Manage procurement requests and approvals
  name: Tropic Requests API
  slug: tropic-requests-api
- baseURL: https://api.tropicapp.io/v1
  baseurl_source: declared
  description: Manage supplier profiles and relationships
  name: Tropic Suppliers API
  slug: tropic-suppliers-api
- baseURL: https://api.tropicapp.io/v1
  baseurl_source: declared
  description: Manage users and access
  name: Tropic Users API
  slug: tropic-users-api
- baseURL: https://api.tropicapp.io/v1
  baseurl_source: declared
  description: Configure and manage webhook subscriptions
  name: Tropic Webhooks API
  slug: tropic-webhooks-api
artifact_total: 32
collections:
- collection_type: postman
  name: Tropic Contracts API
  slug: postman-tropic-contracts-api
- collection_type: postman
  name: Tropic Contracts Requests API
  slug: postman-tropic-requests-api
- collection_type: postman
  name: Tropic Contracts Suppliers API
  slug: postman-tropic-suppliers-api
- collection_type: postman
  name: Tropic Contracts Users API
  slug: postman-tropic-users-api
- collection_type: postman
  name: Tropic Contracts Webhooks API
  slug: postman-tropic-webhooks-api
- collection_type: open
  name: Tropic Contracts API
  slug: open-tropic-contracts-api
- collection_type: open
  name: Tropic Contracts Requests API
  slug: open-tropic-requests-api
- collection_type: open
  name: Tropic Contracts Suppliers API
  slug: open-tropic-suppliers-api
- collection_type: open
  name: Tropic Contracts Users API
  slug: open-tropic-users-api
- collection_type: open
  name: Tropic Contracts Webhooks API
  slug: open-tropic-webhooks-api
- collection_type: open
  name: Tropic API
  slug: open-tropic
common:
- group: commercial
  href: https://artifacts.apis.io/tropic/plans/tropic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tropic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tropic/rate-limits/tropic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tropic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tropic/finops/tropic-finops.yml
  title: ''
  type: FinOps
  url: finops/tropic-finops.yml
- group: other
  href: https://artifacts.apis.io/tropic/capabilities/tropic-capability-edges.yml
  title: Tropic Business Capability Map
  type: CapabilityMap
  url: capabilities/tropic-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tropic/overview
- group: agent
  href: https://artifacts.apis.io/tropic/agentic-access/tropic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tropic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tropic/security/tropic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tropic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tropic/security/tropic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tropic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tropic/authentication/tropic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tropic-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tropicapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.tropicapp.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.tropicapp.io/blog
- group: start
  title: ''
  type: Login
  url: https://app.tropicapp.io/portal/login
- group: build
  title: ''
  type: Integrations
  url: https://www.tropicapp.io/solutions/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tropicapp.io/pricing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tropicapp
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tropicapp
created: '2026-03-16'
description: Tropic is an intelligent procurement platform that combines AI-powered spend management, supplier management, and benchmark data to help organizations find and capture savings opportunities. Tropic's AI agents track renewals, spot shadow spend, flag compliance issues, and automate manual procurement tasks with SKU-level price benchmarks from thousands of actual deals.
examples:
- key_count: 2
  name: Tropic Create Request Example
  slug: tropic-create-request-example
- key_count: 2
  name: Tropic List Contracts Example
  slug: tropic-list-contracts-example
finops:
- has_sources: false
  method: generated
  name: Tropic Finops
  primary_unit: request
  service_category: API
  slug: tropic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tropic.png
json_schemas:
- name: Contract
  property_count: 14
  slug: tropic-contract
- name: Supplier
  property_count: 10
  slug: tropic-supplier
json_structures:
- name: Tropic Contract Structure
  property_count: 0
  slug: tropic-contract-structure
- name: Tropic Supplier Structure
  property_count: 0
  slug: tropic-supplier-structure
jsonld:
- class_count: 22
  name: Tropic Context
  property_count: 8
  slug: tropic-context
layout: provider
modified: '2026-05-19'
name: Tropic
nav: Providers
network: true
overview: 'Tropic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Contracts API, Requests API, Suppliers API, and 2 more. Tagged areas include Benchmarking, Contract Management, Cost Optimization, Procurement, and Renewals.


  The Tropic catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tropic''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Tropic Plans Pricing
  plan_count: 3
  slug: tropic-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Tropic Rate Limits
  slug: tropic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tropic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tropic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Tropic API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 2
    info: 0
    warn: 4
  slug: tropic-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 27.3
    contract_quality: 70.1
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 40.0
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tropic/tropic-2026-06-20T195744.png
security:
- kind: authentication
  name: Tropic Authentication
  slug: tropic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tropic Domain Security
  slug: tropic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tropic Trust Center
  slug: tropic-trust-center
  summary_line: SOC 2, ISO 27001
slug: tropic
tags:
- Benchmarking
- Contract Management
- Cost Optimization
- Procurement
- Renewals
- SaaS Management
- SaaS Procurement
- Spend Management
- Supplier Management
website: https://www.tropicapp.io/
---
