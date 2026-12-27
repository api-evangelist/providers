---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 81.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Adaga solutions Agentic Access
  operation_count: 1
  slug: adagasolutions-lu-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://adagasolutions.lu
  baseurl_source: declared
  description: Model Context Protocol discovery and tool execution
  name: Adaga solutions MCP API
  slug: adagasolutions-lu-mcp-api
artifact_total: 17
asyncapis:
- description: ''
  name: Adagasolutions Lu Webhooks
  slug: adagasolutions-lu-webhooks
common:
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/json-ld/adagasolutions-lu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adagasolutions-lu-context.jsonld
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/vocabulary/adagasolutions-lu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adagasolutions-lu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adagasolutions-lu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/asyncapi/adagasolutions-lu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adagasolutions-lu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/data-model/adagasolutions-lu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adagasolutions-lu-data-model.yml
- group: build
  href: https://artifacts.apis.io/adagasolutions-lu/cli/adagasolutions-lu-cli.yml
  title: ''
  type: CLI
  url: cli/adagasolutions-lu-cli.yml
- group: operate
  href: https://artifacts.apis.io/adagasolutions-lu/changelog/adagasolutions-lu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adagasolutions-lu-changelog.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/conventions/adagasolutions-lu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/adagasolutions-lu-conventions.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/conventions/adagasolutions-lu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adagasolutions-lu-conventions.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/errors/adagasolutions-lu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adagasolutions-lu-problem-types.yml
- group: other
  href: https://artifacts.apis.io/adagasolutions-lu/vendors/adagasolutions-lu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adagasolutions-lu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adagasolutions-lu/scopes/adagasolutions-lu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adagasolutions-lu-scopes.yml
- group: agent
  href: https://artifacts.apis.io/adagasolutions-lu/agentic-access/adagasolutions-lu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adagasolutions-lu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/rules/adagasolutions-lu-rules.yml
  title: ''
  type: Spectral
  url: rules/adagasolutions-lu-rules.yml
- group: auth
  href: https://artifacts.apis.io/adagasolutions-lu/authentication/adagasolutions-lu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adagasolutions-lu-authentication.yml
- group: design
  href: https://artifacts.apis.io/adagasolutions-lu/conformance/adagasolutions-lu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adagasolutions-lu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adagasolutions-lu/well-known/adagasolutions-lu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adagasolutions-lu-well-known.yml
- group: build
  href: https://artifacts.apis.io/adagasolutions-lu/integrations/adagasolutions-lu-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adagasolutions-lu-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.apify.com:443/
- group: start
  title: ''
  type: GettingStarted
  url: https://adagasolutions.lu/toolbox/
- group: commercial
  title: ''
  type: Plans
  url: https://adagasolutions.lu/support/
- group: operate
  title: ''
  type: Support
  url: https://adagasolutions.lu/support/
- group: agent
  title: ''
  type: MCPServerCard
  url: https://adagasolutions.lu/.well-known/mcp/server-card.json
- group: other
  title: ''
  type: ApiCatalog
  url: https://adagasolutions.lu/.well-known/api-catalog
- group: start
  title: ''
  type: ApiOnboarding
  url: https://adagasolutions.lu/.well-known/api-onboarding
- group: auth
  title: ''
  type: OAuthProtectedResource
  url: https://adagasolutions.lu/.well-known/oauth-protected-resource
- group: auth
  title: ''
  type: OAuthAuthorizationServer
  url: https://console-backend.apify.com/.well-known/oauth-authorization-server
- group: start
  title: ''
  type: Signup
  url: https://console.apify.com/account/integrations
- group: other
  title: ''
  type: AgentManifest
  url: https://adagasolutions.lu/.well-known/agent.json
- group: agent
  title: ''
  type: X-AgenticPayments
  url: https://docs.apify.com/platform/integrations/x402
- group: commercial
  href: https://artifacts.apis.io/adagasolutions-lu/plans/adagasolutions-lu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adagasolutions-lu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adagasolutions-lu/llms/adagasolutions-lu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adagasolutions-lu-llms.txt
- group: other
  href: https://artifacts.apis.io/adagasolutions-lu/a2a/adagasolutions-lu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adagasolutions-lu-a2a.yml
- group: agent
  href: https://artifacts.apis.io/adagasolutions-lu/mcp/adagasolutions-lu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adagasolutions-lu-mcp.yml
- group: other
  href: https://artifacts.apis.io/adagasolutions-lu/hosts/adagasolutions-lu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adagasolutions-lu-hosts.yml
- group: auth
  href: https://artifacts.apis.io/adagasolutions-lu/security/adagasolutions-lu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adagasolutions-lu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adagasolutions.lu/
- group: docs
  title: ''
  type: Documentation
  url: https://adagasolutions.lu/apis/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jeffreyturov-dev
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://adagasolutions.lu/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Adaga solutions is a Luxembourg‑based AI and web development agency offering custom, production‑ready applications, data APIs, and intelligent agents. It delivers SaaS multi‑tenant platforms, real‑time dispatch systems, Stripe live payments integration, and a suite of AI‑powered data extraction tools such as SEO audits, web scraping, and document retrieval. Clients across Luxembourg, France, Belgium, and Portugal rely on its robust, scalable solutions for real‑world deployments, emphasizing performance, security, and ongoing technical support.
image: https://adagasolutions.lu/og-image.png
json_schemas:
- name: InitializeRequest
  property_count: 4
  slug: adagasolutions-lu-initialize-request
- name: JsonRpcResponse
  property_count: 4
  slug: adagasolutions-lu-json-rpc-response
- name: RunCancellationRequest
  property_count: 2
  slug: adagasolutions-lu-run-cancellation-request
- name: RunCancellationResponse
  property_count: 7
  slug: adagasolutions-lu-run-cancellation-response
- name: ServiceInfo
  property_count: 5
  slug: adagasolutions-lu-service-info
- name: ToolsCallRequest
  property_count: 4
  slug: adagasolutions-lu-tools-call-request
jsonld:
- class_count: 9
  name: Adagasolutions Lu Context
  property_count: 22
  slug: adagasolutions-lu-context
layout: provider
mcp_servers:
- description: Remote MCP server at adagasolutions.lu.
  name: Adaga solutions MCP Server
  slug: adagasolutions-lu-mcp-yml
modified: '2026-10-29'
name: Adaga solutions
nav: Providers
network: true
overview: 'Adaga solutions publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Company, Full-stack Development, Artificial Intelligence, Software-as-a-Service, and Luxembourg.


  The Adaga solutions catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Adaga solutions'' developer surface includes CLI, changelog, authentication, API reference, getting-started guide, support, signup flow, and 33 more developer resources.'
plans:
- name: Adaga solutions Plans Pricing
  plan_count: 12
  slug: adagasolutions-lu-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Adaga solutions API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: adagasolutions-lu-rules
scopes:
- name: Adaga solutions Scopes
  scope_count: 4
  slug: adagasolutions-lu-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.72
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 80.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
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
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adagasolutions-lu/adagasolutions-lu-2026-11-03T120304.png
security:
- kind: authentication
  name: Adaga solutions Authentication
  slug: adagasolutions-lu-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adaga solutions Domain Security
  slug: adagasolutions-lu-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: adagasolutions-lu-mcp-run-and-cancel
  slug: adagasolutions-lu-mcp-run-and-cancel
  url: https://artifacts.apis.io/adagasolutions-lu/skills/adagasolutions-lu-mcp-run-and-cancel.md
slug: adagasolutions-lu
tags:
- Company
- Full-stack Development
- Artificial Intelligence
- Software-as-a-Service
- Luxembourg
website: https://adagasolutions.lu/
---
