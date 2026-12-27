---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ComputePortal Agentic Access
  operation_count: 9
  slug: computeportal-io-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 2
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) exposing Compute Portal deploy, scale, domain, database, GPU, sandbox and billing operations as tools, with a dry_run/confirm_token safety flow f
  name: Compute Portal MCP Server
  slug: compute-portal-mcp-server
- baseURL: https://api.computeportal.io
  baseurl_source: declared
  description: The Catalog API from ComputePortal, for catalog.
  name: ComputePortal Catalog API
  slug: computeportal-io-catalog-api
- baseURL: https://api.computeportal.io
  baseurl_source: declared
  description: The Health API from ComputePortal, for health.
  name: ComputePortal Health API
  slug: computeportal-io-health-api
- baseURL: https://api.computeportal.io
  baseurl_source: declared
  description: The Metrics API from ComputePortal, for metrics.
  name: ComputePortal Metrics API
  slug: computeportal-io-metrics-api
- baseURL: https://api.computeportal.io
  baseurl_source: declared
  description: The Services API from ComputePortal, for services.
  name: ComputePortal Services API
  slug: computeportal-io-services-api
- baseURL: https://api.computeportal.io
  baseurl_source: declared
  description: The Users API from ComputePortal, for users.
  name: ComputePortal Users API
  slug: computeportal-io-users-api
- baseURL: https://api.computeportal.io
  baseurl_source: declared
  description: The X402 API from ComputePortal, for x402.
  name: ComputePortal X402 API
  slug: computeportal-io-x402-api
artifact_total: 23
asyncapis:
- description: ''
  name: Computeportal Io Webhooks Catalog
  slug: computeportal-io-webhooks-catalog
common:
- group: build
  href: https://artifacts.apis.io/computeportal-io/integrations/computeportal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/computeportal-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/computeportal-io/agentic-access/computeportal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/computeportal-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/computeportal-io/rate-limits/computeportal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/computeportal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/computeportal-io/plans/computeportal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/computeportal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/rules/computeportal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/computeportal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/json-ld/computeportal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/computeportal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/computeportal-io/vocabulary/computeportal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/computeportal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/computeportal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/asyncapi/computeportal-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/computeportal-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/data-model/computeportal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/computeportal-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/computeportal-io/cli/computeportal-io-cli.yml
  title: ''
  type: CLI
  url: cli/computeportal-io-cli.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/conventions/computeportal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/computeportal-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/computeportal-io/scopes/computeportal-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/computeportal-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.computeportal.io/reference.html
- group: design
  href: https://artifacts.apis.io/computeportal-io/lifecycle/computeportal-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/computeportal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/errors/computeportal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/computeportal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/computeportal-io/conformance/computeportal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/computeportal-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/computeportal-io/overlays/computeportal-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/computeportal-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/computeportal-io/llms/computeportal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/computeportal-io-llms.txt
- group: build
  href: https://artifacts.apis.io/computeportal-io/mcp/computeportal-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/computeportal-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/computeportal-io/mcp/computeportal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/computeportal-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/computeportal-io/well-known/computeportal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/computeportal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/computeportal-io/hosts/computeportal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/computeportal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/computeportal-io/packages/computeportal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/computeportal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/computeportal-io/packages/computeportal-io-packages.yml
  title: ''
  type: Packages
  url: packages/computeportal-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.computeportal.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.computeportal.io</code
- group: company
  title: ''
  type: Website
  url: https://computeportal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.computeportal.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.computeportal.io/api-reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.computeportal.io/quickstart.html
- group: commercial
  title: ''
  type: Pricing
  url: https://computeportal.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://computeportal.io/help
- group: company
  title: ''
  type: Blog
  url: https://computeportal.io/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.computeportal.io/
- group: start
  title: ''
  type: SignUp
  url: https://computeportal.io/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://computeportal.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://computeportal.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/computeportal-io/authentication/computeportal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/computeportal-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/computeportal-io/security/computeportal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/computeportal-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://computeportal.io/legal/privacy
created: '2026-12-24'
description: ComputePortal (ComputePortal Inc., a Delaware corporation) runs managed CPU and GPU compute below AWS list price, sold as monthly prepaid plans and deployed from Docker images or GitHub repos through the cpctl CLI, a REST API at api.computeportal.io and a hosted MCP server at mcp.computeportal.io. It publishes a public SKU catalog, x402 USDC pay-per-second pricing for agent wallets, a Streamable HTTP MCP server with OAuth 2.1 discovery, and llms.txt onboarding written for AI agents.
image: https://computeportal.io/assets/logo-light.png
json_schemas:
- name: DeployLatencyPoint
  property_count: 5
  slug: computeportal-io-deploy-latency-point
- name: PriceTable
  property_count: 1
  slug: computeportal-io-price-table
- name: Service
  property_count: 6
  slug: computeportal-io-service
jsonld:
- class_count: 4
  name: Computeportal Io Context
  property_count: 14
  slug: computeportal-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.computeportal.io requiring OAuth; 23 tools listed.
  name: Compute Portal MCP Server
  slug: compute-portal-mcp-server
modified: '2026-12-24'
name: ComputePortal
nav: Providers
network: true
overview: 'ComputePortal publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Health API, Metrics API, and 4 more. Tagged areas include Company, Compute, GPU, Cloud Infrastructure, and Deployment.


  The ComputePortal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ComputePortal''s developer surface includes CLI, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 34 more developer resources.'
plans:
- name: ComputePortal Plans Pricing
  plan_count: 19
  slug: computeportal-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: ComputePortal Rate Limits
  slug: computeportal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ComputePortal API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: computeportal-io-rules
scopes:
- name: ComputePortal Scopes
  scope_count: 7
  slug: computeportal-io-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.06
  coverage:
    artifact_dirs: 29
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ComputePortal Authentication
  slug: computeportal-io-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: ComputePortal Domain Security
  slug: computeportal-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: deploy-a-service
  slug: computeportal-io-deploy-a-service
  url: https://artifacts.apis.io/computeportal-io/skills/computeportal-io-deploy-a-service.md
- name: tear-down-a-service
  slug: computeportal-io-tear-down-a-service
  url: https://artifacts.apis.io/computeportal-io/skills/computeportal-io-tear-down-a-service.md
- name: x402-pay-per-deploy
  slug: computeportal-io-x402-pay-per-deploy
  url: https://artifacts.apis.io/computeportal-io/skills/computeportal-io-x402-pay-per-deploy.md
slug: computeportal-io
tags:
- Company
- Compute
- GPU
- Cloud Infrastructure
- Deployment
- MCP
- AI Agents
- x402
website: https://computeportal.io/
---
