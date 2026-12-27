---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 18
  name: Vehicles.dev Agentic Access
  operation_count: 56
  slug: vehicles-dev-api-agentic-access
  summary_line: 56 operations · 22 acting · 18 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vehicles.dev
  baseurl_source: declared
  description: The main public API. Search current US car listings, decode a VIN, and look up specifications, recalls, photos, market value, depreciation and ownership costs. Price checks rate an asking price and re
  name: Vehicles.dev Vehicles API
  slug: vehicles-dev-api-vehicles-api
- description: Hosted MCP server that gives AI agents the vehicle data lookups and the history report workflow as typed tools. It uses Streamable HTTP and needs a Vehicles.dev API key as a Bearer token. The same too
  name: Vehicles.dev MCP Server
  slug: vehicles-dev-api-mcp
- baseURL: https://api.vehicles.dev
  baseurl_source: declared
  description: 'Account management behind the Vehicles.dev dashboard: API keys, members, invitations, billing and dashboard report orders. It needs a dashboard session token and rejects a normal API key, so it is not'
  name: Vehicles.dev Control API
  slug: vehicles-dev-api-control-api
- baseURL: https://api.vehicles.dev
  baseurl_source: declared
  conformant_ops: 2
  description: Unauthenticated service routes for liveness, readiness and the OpenAPI document. These report on the service and return no vehicle data.
  name: Vehicles.dev Operations API
  slug: vehicles-dev-api-operations-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/vehicles-dev-api/well-known/vehicles-dev-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vehicles-dev-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vehicles-dev-api/agentic-access/vehicles-dev-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vehicles-dev-api-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vehicles-dev-api/finops/vehicles-dev-api-finops.yml
  title: ''
  type: FinOps
  url: finops/vehicles-dev-api-finops.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/rules/vehicles-dev-api-rules.yml
  title: ''
  type: Spectral
  url: rules/vehicles-dev-api-rules.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/json-ld/vehicles-dev-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vehicles-dev-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/vocabulary/vehicles-dev-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vehicles-dev-api-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/vehicles-dev-api/cli/vehicles-dev-api-cli.yml
  title: ''
  type: CLI
  url: cli/vehicles-dev-api-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/vehicles-dev/cli/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/vehicles-dev-api/security/vehicles-dev-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vehicles-dev-api-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/vehicles-dev-api/lifecycle/vehicles-dev-api-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vehicles-dev-api-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/vehicles-dev-api/hosts/vehicles-dev-api-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vehicles-dev-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/vehicles-dev-api/integrations/vehicles-dev-api-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vehicles-dev-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vehicles-dev-api/vendors/vehicles-dev-api-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vehicles-dev-api-vendors.yml
- group: operate
  title: Python SDK releases (the API itself has no changelog)
  type: ChangeLog
  url: https://github.com/vehicles-dev/python-sdk/releases
- group: other
  href: https://artifacts.apis.io/vehicles-dev-api/capabilities/vehicles-dev-api-capability-edges.yml
  title: Vehicles.dev Business Capability Map
  type: X-CapabilityMap
  url: capabilities/vehicles-dev-api-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/vehicles-dev-api/security/vehicles-dev-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vehicles-dev-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vehicles-dev-api/authentication/vehicles-dev-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vehicles-dev-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vehicles.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vehicles.dev/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://vehicles.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vehicles.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vehicles.dev/docs#quickstart
- group: operate
  title: ''
  type: Support
  url: https://vehicles.dev/docs#support
- group: commercial
  title: ''
  type: Pricing
  url: https://vehicles.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://vehicles.dev/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://vehicles.dev/auth/sign-in
- group: commercial
  href: https://artifacts.apis.io/vehicles-dev-api/plans/vehicles-dev-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vehicles-dev-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vehicles-dev-api/rate-limits/vehicles-dev-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vehicles-dev-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/conventions/vehicles-dev-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vehicles-dev-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/conventions/vehicles-dev-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vehicles-dev-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/errors/vehicles-dev-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vehicles-dev-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/lifecycle/vehicles-dev-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vehicles-dev-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/conformance/vehicles-dev-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vehicles-dev-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/vehicles-dev-api/data-model/vehicles-dev-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vehicles-dev-api-data-model.yml
- group: build
  href: https://artifacts.apis.io/vehicles-dev-api/packages/vehicles-dev-api-packages.yml
  title: ''
  type: Packages
  url: packages/vehicles-dev-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/vehicles-dev-api/mcp/vehicles-dev-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vehicles-dev-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/vehicles-dev-api/mcp/vehicles-dev-api-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vehicles-dev-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vehicles-dev-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vehicles.dev/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vehicles-dev
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/vehicles-dev/typescript-sdk
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/vehicles-dev/python-sdk
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/vehicles-dev/examples
- group: docs
  title: Vehicle history reports
  type: Documentation
  url: https://vehicles.dev/vehicle-history-report
- group: docs
  title: Listing alerts
  type: Documentation
  url: https://vehicles.dev/car-listing-alerts-api
created: '2026-08-15'
description: Vehicles.dev is a US vehicle data API covering car listings, market values, price checks with price history, specifications, recalls, VIN decoding, depreciation and ownership costs. It also offers vehicle history reports and daily listing alerts. Data comes from a continuously crawled US listings store and from NHTSA and EPA sources. The REST API has a public OpenAPI contract, and the same data is available to AI agents through a hosted MCP server.
finops:
- has_sources: true
  method: derived
  name: Vehicles.dev Finops
  primary_unit: platform tier
  service_category: ''
  slug: vehicles-dev-api-finops
  template: false
jsonld:
- class_count: 1
  name: Vehicles Dev Api Context
  property_count: 9
  slug: vehicles-dev-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vehicles.dev requiring an API key; 16 tools listed.
  name: Vehicles.dev MCP Server
  slug: vehicles-dev
modified: '2026-12-25'
name: Vehicles.dev
nav: Providers
network: true
overview: 'Vehicles.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Vehicles API, Control API, Operations API, and 1 more. Tagged areas include Automotive, Vehicle Data, VIN Decoding, Vehicle Valuation, and Market Value.


  The Vehicles.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vehicles.dev''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Vehicles.dev Plans Pricing
  plan_count: 4
  slug: vehicles-dev-api-plans-pricing
- name: Vehicles.dev Price Estimates
  plan_count: 0
  slug: vehicles-dev-api-price-estimates
random_paper: 14
rate_limits:
- limit_count: 4
  name: Vehicles.dev Rate Limits
  slug: vehicles-dev-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Vehicles.dev API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 10
  slug: vehicles-dev-api-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.03
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 24.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.3
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 71.5
    discoverability: 65.0
    operational_transparency: 64.3
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vehicles-dev-api/vehicles-dev-api-2026-08-17T082722.png
security:
- kind: authentication
  name: Vehicles.dev Authentication
  slug: vehicles-dev-api-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Vehicles.dev Domain Security
  slug: vehicles-dev-api-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Vehicles.dev Vulnerability Disclosure
  slug: vehicles-dev-api-vulnerability-disclosure
  summary_line: contact published
skill_count: 5
skills:
- name: check-safety-and-running-costs
  slug: vehicles-dev-api-check-safety-and-running-costs
  url: https://artifacts.apis.io/vehicles-dev-api/skills/vehicles-dev-api-check-safety-and-running-costs.md
- name: identify-and-value-a-vin
  slug: vehicles-dev-api-identify-and-value-a-vin
  url: https://artifacts.apis.io/vehicles-dev-api/skills/vehicles-dev-api-identify-and-value-a-vin.md
- name: order-a-vehicle-history-report
  slug: vehicles-dev-api-order-a-vehicle-history-report
  url: https://artifacts.apis.io/vehicles-dev-api/skills/vehicles-dev-api-order-a-vehicle-history-report.md
- name: Search dealer listings and read price history
  slug: vehicles-dev-api-search-listings-and-price-history
  url: https://artifacts.apis.io/vehicles-dev-api/skills/vehicles-dev-api-search-listings-and-price-history.md
- name: search-listings-and-set-alerts
  slug: vehicles-dev-api-search-listings-and-set-alerts
  url: https://artifacts.apis.io/vehicles-dev-api/skills/vehicles-dev-api-search-listings-and-set-alerts.md
slug: vehicles-dev-api
tags:
- Automotive
- Vehicle Data
- VIN Decoding
- Vehicle Valuation
- Market Value
- Vehicle Listings
- Recalls
- NHTSA
- vPIC
- Vehicle Specifications
- Depreciation
- Ownership Costs
- REST
- OpenAPI
- Vehicle Safety
- Car Listings
- Marketplace
- Pricing
- Cost of Ownership
- Vehicle Images
- MCP
- Agent Tools
- Machine Learning
- Price History
- Vehicle History Reports
website: https://vehicles.dev/
---
