---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Granular (Corteva Agriscience) Agentic Access
  operation_count: 7
  slug: granular-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Granular Insights provides analytics and reporting APIs for farm operations, enabling agronomic analysis, yield benchmarking, and field performance reporting for precision agriculture workflows.
  name: Granular Insights API
  slug: granular-insights-api
- baseURL: https://api.granular.ag
  baseurl_source: declared
  description: Field activities — planting, application, harvest
  name: Granular (Corteva Agriscience) Activities API
  slug: granular-activities-api
- baseURL: https://api.granular.ag
  baseurl_source: declared
  description: Crop plans and variety information
  name: Granular (Corteva Agriscience) Crops API
  slug: granular-crops-api
- baseURL: https://api.granular.ag
  baseurl_source: declared
  description: Farm entity management
  name: Granular (Corteva Agriscience) Farms API
  slug: granular-farms-api
- baseURL: https://api.granular.ag
  baseurl_source: declared
  description: Field boundary and attribute management
  name: Granular (Corteva Agriscience) Fields API
  slug: granular-fields-api
- baseURL: https://api.granular.ag
  baseurl_source: declared
  description: Farm financial records and cost tracking
  name: Granular (Corteva Agriscience) Financials API
  slug: granular-financials-api
artifact_total: 22
collections:
- collection_type: open
  name: Granular Farm Management Activities API
  slug: open-granular-activities-api
- collection_type: open
  name: Granular Farm Management Activities Crops API
  slug: open-granular-crops-api
- collection_type: open
  name: Granular Farm Management API
  slug: open-granular-farm-management
- collection_type: open
  name: Granular Farm Management Activities Farms API
  slug: open-granular-farms-api
- collection_type: open
  name: Granular Farm Management Activities Fields API
  slug: open-granular-fields-api
- collection_type: open
  name: Granular Farm Management Activities Financials API
  slug: open-granular-financials-api
common:
- group: commercial
  href: https://artifacts.apis.io/granular/finops/granular-finops.yml
  title: ''
  type: FinOps
  url: finops/granular-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://us.app.granular.ag/blog/
- group: other
  href: https://artifacts.apis.io/granular/capabilities/granular-capability-edges.yml
  title: Granular (Corteva Agriscience) Business Capability Map
  type: CapabilityMap
  url: capabilities/granular-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/granular/agentic-access/granular-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/granular-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/granular/security/granular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granular-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/granular/authentication/granular-authentication.yml
  title: ''
  type: Authentication
  url: authentication/granular-authentication.yml
- group: auth
  href: https://artifacts.apis.io/granular/scopes/granular-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/granular-scopes.yml
- group: design
  href: https://artifacts.apis.io/granular/lifecycle/granular-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/granular-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/granular/conformance/granular-conformance.yml
  title: ''
  type: Conformance
  url: conformance/granular-conformance.yml
- group: build
  href: https://artifacts.apis.io/granular/packages/granular-packages.yml
  title: ''
  type: Packages
  url: packages/granular-packages.yml
- group: commercial
  href: https://artifacts.apis.io/granular/plans/granular-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/granular-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/granular/rate-limits/granular-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/granular-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://support.insights.granular.ag/hc/en-us
- group: company
  title: ''
  type: Website
  url: https://granular.ag/
- group: start
  title: ''
  type: Portal
  url: https://us.app.granular.ag/
coverage:
  checked: '2026-09-12'
  detail: Granular Insights runs a real Kong API gateway at us.insights.granular.ag whose /api routes answer '{"message":"no Route matched with those values"}' to an unauthenticated caller, but there is no developer portal, no API reference and no spec anywhere public — every Granular surface redirects into a tenant sign-in, and the api.granular.ag host this record has always carried has no DNS record at all.
  evidence:
  - status: 404
    url: https://us.insights.granular.ag/api
  - status: 301
    url: https://granular.ag/
  - status: 0
    url: https://api.granular.ag/
  - status: 403
    url: https://us.app.granular.ag/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-04-28'
description: Granular is a farm management platform now part of Corteva Agriscience, providing APIs for crop planning, field records management, financial analysis, and farm operational tracking. The platform serves commercial agriculture operations with data-driven decision support tools.
finops:
- has_sources: false
  method: generated
  name: Granular (Corteva Agriscience) Finops
  primary_unit: request
  service_category: API
  slug: granular-finops
  template: true
json_schemas:
- name: Granular Farm Field
  property_count: 15
  slug: granular-field
jsonld:
- class_count: 9
  name: Granular Context
  property_count: 16
  slug: granular-context
layout: provider
modified: '2026-10-06'
name: Granular (Corteva Agriscience)
nav: Providers
network: true
overview: 'Granular (Corteva Agriscience) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Activities API, Crops API, Farms API, and 3 more. Tagged areas include Agriculture, Farm Management, Finance, Crop Planning, and Agronomy.


  The Granular (Corteva Agriscience) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Granular (Corteva Agriscience)''s developer surface includes engineering blog, authentication, support, developer portal, and 11 more developer resources.'
plans:
- name: Granular (Corteva Agriscience) Plans Pricing
  plan_count: 0
  slug: granular-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Granular (Corteva Agriscience) Rate Limits
  slug: granular-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Granular (Corteva Agriscience) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: granular-jsonschema-spectral-rules
scopes:
- name: Granular (Corteva Agriscience) Scopes
  scope_count: 2
  slug: granular-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.56
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 28.0
    contract_quality: 61.2
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/granular/granular-2026-06-20T182321.png
security:
- kind: authentication
  name: Granular (Corteva Agriscience) Authentication
  slug: granular-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Granular (Corteva Agriscience) Domain Security
  slug: granular-domain-security
  summary_line: TLSv1.3 · DMARC
slug: granular
tags:
- Agriculture
- Farm Management
- Finance
- Crop Planning
- Agronomy
- AgTech
website: https://granular.ag/
---
