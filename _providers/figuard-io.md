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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{figuardServer}/api/v1
  baseurl_source: declared
  description: The FiGuard REST API is served by a self-hosted FiGuard server (Spring Boot, default port 8080, served at the operator's own host). It creates and manages budgets with allocations, pre-authorizes agen
  name: FiGuard API
  slug: figuard-api
artifact_total: 19
asyncapis:
- description: ''
  name: Figuard Io Webhooks Catalog
  slug: figuard-io-webhooks-catalog
common:
- group: design
  href: https://artifacts.apis.io/figuard-io/rules/figuard-io-rules.yml
  title: ''
  type: Spectral
  url: rules/figuard-io-rules.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/json-ld/figuard-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/figuard-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/figuard-io/vocabulary/figuard-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/figuard-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/figuard-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/asyncapi/figuard-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/figuard-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/data-model/figuard-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/figuard-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/figuard-io/changelog/figuard-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/figuard-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/conventions/figuard-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/figuard-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/conventions/figuard-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/figuard-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/figuard-io/sandbox/figuard-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/figuard-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/figuard/figuard-core/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/figuard-io/security/figuard-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/figuard-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/figuard-io/authentication/figuard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/figuard-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/lifecycle/figuard-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/figuard-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/errors/figuard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/figuard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/figuard-io/conformance/figuard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/figuard-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/figuard-io/mcp/figuard-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/figuard-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/figuard-io/mcp/figuard-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/figuard-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/figuard-io/hosts/figuard-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/figuard-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/figuard-io/integrations/figuard-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/figuard-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/figuard-io/vendors/figuard-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/figuard-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/figuard-io/packages/figuard-io-packages.yml
  title: ''
  type: SDKs
  url: packages/figuard-io-packages.yml
- group: build
  href: https://artifacts.apis.io/figuard-io/packages/figuard-io-packages.yml
  title: ''
  type: Packages
  url: packages/figuard-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/figuard-io/security/figuard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figuard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://figuard.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/figuard
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/figuard/figuard-core
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/figuard/figuard-core/tree/main/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/figuard/figuard-core/blob/main/docs/api-reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/figuard/figuard-core/blob/main/docs/self-hosting.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/figuard/figuard-core/issues
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/figuard/figuard-core/blob/main/ROADMAP.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/figuard/figuard-core/blob/main/LICENSE
created: '2026-12-25'
description: 'FiGuard is open-source, self-hostable runtime authorization for AI agents: before an agent spends money, tokens, API calls or any other bounded resource, FiGuard checks budget limits, category allocations, velocity and duplicate rules and reserves capacity, then settles the reservation on confirm, fail or void and writes an append-only audit ledger. It ships as a Java server with a REST API, Python and TypeScript SDKs that can also run embedded against local SQLite, and an MCP server for Claude Code, Cursor and Claude Desktop.'
image: https://figuard.io/og-image.svg
json_schemas:
- name: PostApiV1AuthorizeRequest
  property_count: 16
  slug: figuard-io-post-api-v1-authorize-request
- name: PostApiV1AuthorizeResponse
  property_count: 10
  slug: figuard-io-post-api-v1-authorize-response
- name: PostApiV1BudgetsRequest
  property_count: 21
  slug: figuard-io-post-api-v1-budgets-request
- name: PostApiV1BudgetsResponse
  property_count: 27
  slug: figuard-io-post-api-v1-budgets-response
- name: PostApiV1EventsIdConfirmResponse
  property_count: 20
  slug: figuard-io-post-api-v1-events-id-confirm-response
- name: PostApiV1EventsIdFailResponse
  property_count: 20
  slug: figuard-io-post-api-v1-events-id-fail-response
jsonld:
- class_count: 63
  name: Figuard Io Context
  property_count: 128
  slug: figuard-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 16 tools listed.
  name: FiGuard MCP server
  slug: figuard-mcp-server
modified: '2026-12-25'
name: FiGuard
nav: Providers
network: true
overview: 'FiGuard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Authorization, Budgets, Spend Management, and Open Source.


  The FiGuard catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FiGuard''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 26 more developer resources.'
plans:
- name: FiGuard Plans Pricing
  plan_count: 0
  slug: figuard-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: FiGuard Rate Limits
  slug: figuard-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: FiGuard API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: figuard-io-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 35.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 59.9
    discoverability: 65.0
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FiGuard Authentication
  slug: figuard-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FiGuard Domain Security
  slug: figuard-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FiGuard Vulnerability Disclosure
  slug: figuard-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: authorize-agent-spend
  slug: figuard-io-authorize-agent-spend
  url: https://artifacts.apis.io/figuard-io/skills/figuard-io-authorize-agent-spend.md
- name: delegate-budget-to-sub-agent
  slug: figuard-io-delegate-budget-to-sub-agent
  url: https://artifacts.apis.io/figuard-io/skills/figuard-io-delegate-budget-to-sub-agent.md
- name: figuard-webhook-alerts
  slug: figuard-io-webhook-alerts
  url: https://artifacts.apis.io/figuard-io/skills/figuard-io-webhook-alerts.md
slug: figuard-io
tags:
- AI Agents
- Authorization
- Budgets
- Spend Management
- Open Source
- MCP
- Audit
website: https://figuard.io/
---
