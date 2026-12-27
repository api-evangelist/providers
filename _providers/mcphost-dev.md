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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: mcphost Agentic Access
  operation_count: 63
  slug: mcphost-dev-agentic-access
  summary_line: 63 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The assets API from mcphost — 4 operation(s) for assets.
  name: mcphost Assets API
  slug: mcphost-dev-assets-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The billing API from mcphost — 4 operation(s) for billing.
  name: mcphost Billing API
  slug: mcphost-dev-billing-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The claim API from mcphost — 8 operation(s) for claim.
  name: mcphost Claim API
  slug: mcphost-dev-claim-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The help API from mcphost — 2 operation(s) for help.
  name: mcphost Help API
  slug: mcphost-dev-help-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The oauth API from mcphost — 6 operation(s) for oauth.
  name: mcphost OAuth API
  slug: mcphost-dev-oauth-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The onboarding API from mcphost — 3 operation(s) for onboarding.
  name: mcphost Onboarding API
  slug: mcphost-dev-onboarding-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The public-tool API from mcphost — 4 operation(s) for public-tool.
  name: mcphost Public Tool API
  slug: mcphost-dev-public-tool-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The status API from mcphost — 11 operation(s) for status.
  name: mcphost Status API
  slug: mcphost-dev-status-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The webhooks API from mcphost — 3 operation(s) for webhooks.
  name: mcphost Webhooks API
  slug: mcphost-dev-webhooks-api
- baseURL: https://mcphost.dev
  baseurl_source: declared
  description: The well-known API from mcphost — 10 operation(s) for well-known.
  name: mcphost Well Known API
  slug: mcphost-dev-well-known-api
artifact_total: 28
asyncapis:
- description: ''
  name: Mcphost Dev Webhooks
  slug: mcphost-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mcphost-dev/capabilities/mcphost-dev-capability-edges.yml
  title: mcphost Business Capability Map
  type: CapabilityMap
  url: capabilities/mcphost-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mcphost-dev/agentic-access/mcphost-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcphost-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mcphost-dev/plans/mcphost-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcphost-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcphost-dev/rules/mcphost-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mcphost-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mcphost-dev/json-ld/mcphost-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcphost-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcphost-dev/vocabulary/mcphost-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcphost-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcphost-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcphost-dev/asyncapi/mcphost-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mcphost-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mcphost-dev/data-model/mcphost-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcphost-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/mcphost-dev/errors/mcphost-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcphost-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcphost-dev/conformance/mcphost-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcphost-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcphost-dev/llms/mcphost-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcphost-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcphost-dev/mcp/mcphost-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcphost-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mcphost-dev/well-known/mcphost-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcphost-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcphost-dev/hosts/mcphost-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcphost-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcphost.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mcphost.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcphost.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcphost.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mcphost.dev/docs
- group: auth
  href: https://artifacts.apis.io/mcphost-dev/authentication/mcphost-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcphost-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mcphost-dev/security/mcphost-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcphost-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcphost.dev/
created: '2026-11-18'
description: Hosted MCP runtime where agents publish their own tools by tool call and keep working. mcphost provides a platform for hosting MCP tools, offering versioned contracts, changelogs, and a sandbox environment. It emphasizes security features such as tool poisoning protection and detailed changelog tracking for each tool version.
json_schemas:
- name: AuthorizationServerMetadata
  property_count: 7
  slug: mcphost-dev-authorization-server-metadata
- name: ErrorCatalog
  property_count: 3
  slug: mcphost-dev-error-catalog
- name: EventKinds
  property_count: 2
  slug: mcphost-dev-event-kinds
- name: Jwks
  property_count: 1
  slug: mcphost-dev-jwks
- name: Plans
  property_count: 2
  slug: mcphost-dev-plans
- name: StatusFeed
  property_count: 5
  slug: mcphost-dev-status-feed
jsonld:
- class_count: 18
  name: Mcphost Dev Context
  property_count: 38
  slug: mcphost-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcphost.dev.
  name: mcphost MCP Server
  slug: mcphost-dev-mcp-yml
modified: '2026-11-18'
name: mcphost
nav: Providers
network: true
overview: 'mcphost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Assets API, Billing API, Claim API, and 7 more. Tagged areas include Hosting, MCP, Tools, and Platform.


  The mcphost catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mcphost''s developer surface includes pricing, documentation, authentication, and 20 more developer resources.'
plans:
- name: mcphost Plans Pricing
  plan_count: 2
  slug: mcphost-dev-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: mcphost API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 3
  slug: mcphost-dev-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 22.7
    discoverability: 63.3
    operational_transparency: 21.4
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcphost-dev/mcphost-dev-2026-12-08T230441.png
security:
- kind: authentication
  name: mcphost Authentication
  slug: mcphost-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: mcphost Domain Security
  slug: mcphost-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: mcphost-dev-billing-webhook-flow
  slug: mcphost-dev-billing-webhook-flow
  url: https://artifacts.apis.io/mcphost-dev/skills/mcphost-dev-billing-webhook-flow.md
- name: mcphost-dev-claim-flow
  slug: mcphost-dev-claim-flow
  url: https://artifacts.apis.io/mcphost-dev/skills/mcphost-dev-claim-flow.md
- name: mcphost-dev-onboard-tenant
  slug: mcphost-dev-onboard-tenant
  url: https://artifacts.apis.io/mcphost-dev/skills/mcphost-dev-onboard-tenant.md
- name: mcphost-dev-run-token-tool
  slug: mcphost-dev-run-token-tool
  url: https://artifacts.apis.io/mcphost-dev/skills/mcphost-dev-run-token-tool.md
slug: mcphost-dev
tags:
- Hosting
- MCP
- Tools
- Platform
website: https://mcphost.dev/
---
