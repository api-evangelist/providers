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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CarVector.io Agentic Access
  operation_count: 9
  slug: carvector-io-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.carvector.io
  baseurl_source: declared
  description: OBD-II diagnostic trouble code reference.
  name: CarVector.io DTC API
  slug: carvector-io-dtc-api
- baseURL: https://api.carvector.io
  baseurl_source: declared
  description: Service health and this description.
  name: CarVector.io Meta API
  slug: carvector-io-meta-api
- baseURL: https://api.carvector.io
  baseurl_source: declared
  description: Recalls, complaints, service bulletins and investigations for one vehicle.
  name: CarVector.io Safety API
  slug: carvector-io-safety-api
- baseURL: https://api.carvector.io
  baseurl_source: declared
  description: Catalog search and vehicle specs.
  name: CarVector.io Vehicles API
  slug: carvector-io-vehicles-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/carvector-io/agentic-access/carvector-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carvector-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/carvector-io/rate-limits/carvector-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carvector-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carvector-io/plans/carvector-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carvector-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/rules/carvector-io-rules.yml
  title: ''
  type: Spectral
  url: rules/carvector-io-rules.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/json-ld/carvector-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carvector-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/carvector-io/vocabulary/carvector-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carvector-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/carvector-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/data-model/carvector-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carvector-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/carvector-io/changelog/carvector-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carvector-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/conventions/carvector-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carvector-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/lifecycle/carvector-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carvector-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/errors/carvector-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carvector-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carvector-io/conformance/carvector-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carvector-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/carvector-io/overlays/carvector-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/carvector-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/carvector-io/llms/carvector-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carvector-io-llms.txt
- group: build
  href: https://artifacts.apis.io/carvector-io/mcp/carvector-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/carvector-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/carvector-io/mcp/carvector-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/carvector-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/carvector-io/hosts/carvector-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/carvector-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/carvector-io/integrations/carvector-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/carvector-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/carvector-io/packages/carvector-io-packages.yml
  title: ''
  type: SDKs
  url: packages/carvector-io-packages.yml
- group: build
  href: https://artifacts.apis.io/carvector-io/packages/carvector-io-packages.yml
  title: ''
  type: Packages
  url: packages/carvector-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/carvector-io/authentication/carvector-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carvector-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carvector-io/security/carvector-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carvector-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carvector.io/
- group: docs
  title: ''
  type: Documentation
  url: https://carvector.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://carvector.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://carvector.io/docs/quickstart
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://carvector.io/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://carvector.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://carvector.io/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://carvector.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://carvector.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://carvector.io/status
- group: start
  title: ''
  type: SignUp
  url: https://carvector.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://carvector.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carvector.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carvector.io/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carvectorio
- group: other
  title: ''
  type: X
  url: https://x.com/carvectorio
created: '2026-12-24'
description: CarVector.io is a vehicle intelligence API that delivers vehicle specifications, images, safety recalls, owner complaints, technical service bulletins (TSBs), defect investigations and diagnostic trouble code (DTC) reference data through a single REST API with one key. It aggregates multi-source verified data for developers building fleet, insurance, shop-management and AI-agent applications, offers a free tier, and publishes an MCP server (carvector-mcp) for agent access.
image: https://carvector.io/brand/carvectorio/apple-touch-icon.png
json_schemas:
- name: ComplaintsResponse
  property_count: 6
  slug: carvector-io-complaints-response
- name: Dtc
  property_count: 9
  slug: carvector-io-dtc
- name: InvestigationsResponse
  property_count: 5
  slug: carvector-io-investigations-response
- name: RecallsResponse
  property_count: 5
  slug: carvector-io-recalls-response
- name: Vehicle
  property_count: 20
  slug: carvector-io-vehicle
- name: VehicleSearchResponse
  property_count: 5
  slug: carvector-io-vehicle-search-response
jsonld:
- class_count: 19
  name: Carvector Io Context
  property_count: 97
  slug: carvector-io-context
layout: provider
mcp_servers:
- description: First-party CarVector Model Context Protocol server exposing vehicle search, specs, federal recalls, owner complaints, service-bulletin index, defect investigations and OBD-II DTC reference. Offered b
  name: CarVector MCP Server
  slug: carvector-mcp-server
modified: '2026-12-24'
name: CarVector.io
nav: Providers
network: true
overview: 'CarVector.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including DTC API, Meta API, Safety API, and 1 more. Tagged areas include Company, Automotive, Vehicle Data, Vehicle Recalls, and Diagnostic Trouble Codes.


  The CarVector.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CarVector.io''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: CarVector.io Plans Pricing
  plan_count: 5
  slug: carvector-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: CarVector.io Rate Limits
  slug: carvector-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: CarVector.io API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: carvector-io-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 63.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 82.8
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CarVector.io Authentication
  slug: carvector-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CarVector.io Domain Security
  slug: carvector-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dtc-lookup
  slug: carvector-io-dtc-lookup
  url: https://artifacts.apis.io/carvector-io/skills/carvector-io-dtc-lookup.md
- name: vehicle-recall-check
  slug: carvector-io-vehicle-recall-check
  url: https://artifacts.apis.io/carvector-io/skills/carvector-io-vehicle-recall-check.md
- name: vehicle-safety-profile
  slug: carvector-io-vehicle-safety-profile
  url: https://artifacts.apis.io/carvector-io/skills/carvector-io-vehicle-safety-profile.md
slug: carvector-io
tags:
- Company
- Automotive
- Vehicle Data
- Vehicle Recalls
- Diagnostic Trouble Codes
- MCP
- Fleet Management
website: https://carvector.io/
---
