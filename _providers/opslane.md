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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.opslane.com
  baseurl_source: declared
  description: 'The Opslane HTTP API served by the ingestion service: SDK ingest of error events, session recordings and replays (X-API-Key ingest keys), source-map upload (secret source-map keys), agent setup sessio'
  name: Opslane API
  slug: opslane-api
- description: Remote Model Context Protocol server at POST /mcp that lets a coding agent read the latest daily summary, fetch an issue with its evidence, count related events, read the browser session timeline, and
  name: Opslane MCP Server
  slug: opslane-mcp
artifact_total: 15
asyncapis:
- description: ''
  name: Opslane Webhooks
  slug: opslane-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/opslane/lifecycle/opslane-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opslane-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opslane/lifecycle/opslane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opslane-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/opslane/plans/opslane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opslane-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opslane/rules/opslane-rules.yml
  title: ''
  type: Spectral
  url: rules/opslane-rules.yml
- group: design
  href: https://artifacts.apis.io/opslane/json-ld/opslane-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opslane-context.jsonld
- group: design
  href: https://artifacts.apis.io/opslane/vocabulary/opslane-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opslane-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opslane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opslane/asyncapi/opslane-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opslane-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opslane/data-model/opslane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opslane-data-model.yml
- group: operate
  href: https://artifacts.apis.io/opslane/changelog/opslane-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opslane-changelog.yml
- group: design
  href: https://artifacts.apis.io/opslane/conventions/opslane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opslane-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opslane/authentication/opslane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opslane-authentication.yml
- group: design
  href: https://artifacts.apis.io/opslane/errors/opslane-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/opslane-error-codes.yml
- group: design
  href: https://artifacts.apis.io/opslane/errors/opslane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opslane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opslane/conformance/opslane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opslane-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opslane/llms/opslane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opslane-llms.txt
- group: build
  href: https://artifacts.apis.io/opslane/mcp/opslane-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opslane-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opslane/mcp/opslane-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opslane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opslane/well-known/opslane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opslane-well-known.yml
- group: other
  href: https://artifacts.apis.io/opslane/hosts/opslane-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opslane-hosts.yml
- group: build
  href: https://artifacts.apis.io/opslane/integrations/opslane-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opslane-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opslane/vendors/opslane-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opslane-vendors.yml
- group: build
  href: https://artifacts.apis.io/opslane/packages/opslane-packages.yml
  title: ''
  type: SDKs
  url: packages/opslane-packages.yml
- group: build
  href: https://artifacts.apis.io/opslane/packages/opslane-packages.yml
  title: ''
  type: Packages
  url: packages/opslane-packages.yml
- group: auth
  href: https://artifacts.apis.io/opslane/security/opslane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opslane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opslane.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opslane.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opslane.com/reference/http-routes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opslane.com/quickstart/self-host/
- group: company
  title: ''
  type: Blog
  url: https://www.opslane.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opslane
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/opslane/opslane
- group: start
  title: ''
  type: Login
  url: https://app.opslane.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.opslane.com/#pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.opslane.com/mcp
  - status: 403
    url: https://api.opslane.com/mcp
  - status: 200
    url: https://opslane.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Opslane is a Y Combinator-backed developer tool that watches errors and session recordings from a web app, investigates the ones worth fixing against the connected GitHub repository, and opens a pull request whose build and tests ran in a sandbox; when it cannot fix something it records a reason code. It is open source and self-hostable with Docker Compose, with a hosted service at app.opslane.com. Developers integrate through the @opslane/sdk browser SDK (React, Vue, vanilla JS), source-map uploads, a documented HTTP API with project-scoped keys, and a remote MCP server that lets coding agents such as Claude Code or Codex read the daily digest, open issues with evidence, and link fix pull requests.
image: https://www.opslane.com/og-image.png?v=4
json_schemas:
- name: PostApiV1AgentApproveSessionidRequest
  property_count: 1
  slug: opslane-post-api-v1-agent-approve-sessionid-request
- name: PostApiV1AgentSetupRequest
  property_count: 3
  slug: opslane-post-api-v1-agent-setup-request
- name: PostApiV1ProjectsProjectidIncidentsIncidentidFixRequest
  property_count: 2
  slug: opslane-post-api-v1-projects-projectid-incidents-incidentid-fix-request
jsonld:
- class_count: 3
  name: Opslane Context
  property_count: 6
  slug: opslane-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.opslane.com over streamable HTTP requiring an API key; 5 tools listed.
  name: Opslane MCP Server
  slug: opslane-mcp-server
modified: '2026-12-23'
name: Opslane
nav: Providers
network: true
overview: 'Opslane is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Error Monitoring, Session Replay, Developer Tools, and AI Agents.


  The Opslane catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Opslane''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Opslane Plans Pricing
  plan_count: 2
  slug: opslane-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Opslane Rate Limits
  slug: opslane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Opslane API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 5
  slug: opslane-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 40.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 31.6
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Opslane Authentication
  slug: opslane-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: Opslane Domain Security
  slug: opslane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: opslane-setup
  slug: opslane-setup
  url: https://artifacts.apis.io/opslane/skills/opslane-setup.md
- name: opslane
  slug: opslane
  url: https://artifacts.apis.io/opslane/skills/opslane.md
slug: opslane
tags:
- Company
- Error Monitoring
- Session Replay
- Developer Tools
- AI Agents
- MCP
- Open Source
- Debugging
website: https://opslane.com
---
