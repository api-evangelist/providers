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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: Plasmatic Agentic Access
  operation_count: 48
  slug: goplasmatic-io-agentic-access
  summary_line: 48 operations · 22 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Admin audit-log history
  name: Plasmatic Audit API
  slug: goplasmatic-io-audit-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Database backup management (SQLite only)
  name: Plasmatic Backups API
  slug: goplasmatic-io-backups-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Channel response-cache invalidation by namespace
  name: Plasmatic Cache API
  slug: goplasmatic-io-cache-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: 'Per-(channel, connector) circuit breakers: this node''s states, and a reset that reaches every node'
  name: Plasmatic Circuit Breakers API
  slug: goplasmatic-io-circuit-breakers-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Immutable v2 connection revisions and audited health probes
  name: Plasmatic Connections API
  slug: goplasmatic-io-connections-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: 'Scheduled runs: the durable occurrence ledger, per-schedule status, and manual triggers'
  name: Plasmatic Cron API
  slug: goplasmatic-io-cron-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Data processing
  name: Plasmatic Data API
  slug: goplasmatic-io-data-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Immutable v2 deployment planning, CAS apply, convergence, and rollback
  name: Plasmatic Deployments API
  slug: goplasmatic-io-deployments-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: What this node serves
  name: Plasmatic Engine API
  slug: goplasmatic-io-engine-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Engine function schemas
  name: Plasmatic Functions API
  slug: goplasmatic-io-functions-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Health and metrics
  name: Plasmatic Operational API
  slug: goplasmatic-io-operational-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: V2 connector provider package authoring, upload, admission, and revocation
  name: Plasmatic Providers API
  slug: goplasmatic-io-providers-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Dead-letter queue inspection, replay, and purge
  name: Plasmatic Trace DLQ API
  slug: goplasmatic-io-trace-dlq-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Execution trace listing and polling
  name: Plasmatic Traces API
  slug: goplasmatic-io-traces-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/goplasmatic-io/agentic-access/goplasmatic-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goplasmatic-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/goplasmatic-io/rate-limits/goplasmatic-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goplasmatic-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goplasmatic-io/plans/goplasmatic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goplasmatic-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/rules/goplasmatic-io-rules.yml
  title: ''
  type: Spectral
  url: rules/goplasmatic-io-rules.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/json-ld/goplasmatic-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/goplasmatic-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/vocabulary/goplasmatic-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/goplasmatic-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/goplasmatic-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/data-model/goplasmatic-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goplasmatic-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/goplasmatic-io/cli/goplasmatic-io-cli.yml
  title: ''
  type: CLI
  url: cli/goplasmatic-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/goplasmatic-io/changelog/goplasmatic-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goplasmatic-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/conventions/goplasmatic-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goplasmatic-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/conventions/goplasmatic-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goplasmatic-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/goplasmatic-io/sandbox/goplasmatic-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/goplasmatic-io-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/goplasmatic-io/lifecycle/goplasmatic-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/goplasmatic-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/lifecycle/goplasmatic-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goplasmatic-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/errors/goplasmatic-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/goplasmatic-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/errors/goplasmatic-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goplasmatic-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/goplasmatic-io/conformance/goplasmatic-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goplasmatic-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/goplasmatic-io/overlays/goplasmatic-io-orion-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goplasmatic-io-orion-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/goplasmatic-io/llms/goplasmatic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goplasmatic-io-llms.txt
- group: build
  href: https://artifacts.apis.io/goplasmatic-io/mcp/goplasmatic-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/goplasmatic-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/goplasmatic-io/mcp/goplasmatic-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goplasmatic-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/goplasmatic-io/hosts/goplasmatic-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goplasmatic-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/goplasmatic-io/integrations/goplasmatic-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/goplasmatic-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/goplasmatic-io/vendors/goplasmatic-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/goplasmatic-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/goplasmatic-io/packages/goplasmatic-io-packages.yml
  title: ''
  type: SDKs
  url: packages/goplasmatic-io-packages.yml
- group: build
  href: https://artifacts.apis.io/goplasmatic-io/packages/goplasmatic-io-packages.yml
  title: ''
  type: Packages
  url: packages/goplasmatic-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/goplasmatic-io/authentication/goplasmatic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goplasmatic-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/goplasmatic-io/security/goplasmatic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goplasmatic-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goplasmatic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goplasmatic.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.goplasmatic.io/reference/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.goplasmatic.io/get-started/quickstart.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.goplasmatic.io/releases/history-1.x.html
- group: design
  title: ''
  type: Versioning
  url: https://docs.goplasmatic.io/releases/versioning-policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoPlasmatic
- group: operate
  title: ''
  type: Support
  url: https://goplasmatic.io/contact
- group: company
  title: ''
  type: About
  url: https://goplasmatic.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goplasmatic.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goplasmatic.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.goplasmatic.io/llms.txt
created: '2026-12-25'
description: 'Plasmatic (Plasmatic Solutions Pte. Ltd., Singapore, founded 2025) builds Orion, a governed services platform for teams building software with AI. Orion is a declarative services runtime written in Rust for REST APIs, webhooks, background jobs, event consumers, GraphQL APIs and Server-Sent Events: workflows, channels and connectors are defined as JSON, validated and tested offline with orion-cli, compiled into immutable deployments and applied or rolled back through the Orion admin API. It ships as an open-source Community edition and Standard and Enterprise editions.'
image: https://goplasmatic.io/og-image.png
json_schemas:
- name: Data_CronOccurrenceResponse
  property_count: 1
  slug: goplasmatic-io-data-cron-occurrence-response
- name: Data_Vec_CatalogueEntry
  property_count: 1
  slug: goplasmatic-io-data-vec-catalogue-entry
- name: Data_Vec_CronScheduleStatusResponse
  property_count: 1
  slug: goplasmatic-io-data-vec-cron-schedule-status-response
- name: Page_ConnectionRevisionResponse
  property_count: 4
  slug: goplasmatic-io-page-connection-revision-response
- name: Page_CronOccurrenceSummaryResponse
  property_count: 4
  slug: goplasmatic-io-page-cron-occurrence-summary-response
- name: Page_TraceListItem
  property_count: 4
  slug: goplasmatic-io-page-trace-list-item
jsonld:
- class_count: 113
  name: Goplasmatic Io Context
  property_count: 247
  slug: goplasmatic-io-context
layout: provider
mcp_servers:
- description: Official local MCP server shipped inside orion-cli (`orion-cli mcp serve`), registered in the official MCP Registry as io.github.GoPlasmatic/orion ("Build and operate declarative REST/Kafka services o
  name: Plasmatic Orion MCP server (orion-cli mcp serve)
  slug: plasmatic-orion-mcp-server-orion-cli-mcp-serve
modified: '2026-12-25'
name: Plasmatic
nav: Providers
network: true
overview: 'Plasmatic publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Audit API, Backups API, Cache API, and 11 more. Tagged areas include Company, Services Runtime, Workflows, Webhook, and Rust.


  The Plasmatic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plasmatic''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 34 more developer resources.'
plans:
- name: Plasmatic Plans Pricing
  plan_count: 3
  slug: goplasmatic-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Plasmatic Rate Limits
  slug: goplasmatic-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Plasmatic API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 15
  slug: goplasmatic-io-rules
score:
  band: strong
  composite: 57.8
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
    base: 58.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 71.7
    developer_ergonomics: 69.2
    discoverability: 63.3
    operational_transparency: 54.8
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
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 14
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plasmatic Authentication
  slug: goplasmatic-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Plasmatic Domain Security
  slug: goplasmatic-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: deploy-definition-set
  slug: goplasmatic-io-deploy-definition-set
  url: https://artifacts.apis.io/goplasmatic-io/skills/goplasmatic-io-deploy-definition-set.md
- name: invoke-channel
  slug: goplasmatic-io-invoke-channel
  url: https://artifacts.apis.io/goplasmatic-io/skills/goplasmatic-io-invoke-channel.md
- name: recover-failed-executions
  slug: goplasmatic-io-recover-failed-executions
  url: https://artifacts.apis.io/goplasmatic-io/skills/goplasmatic-io-recover-failed-executions.md
slug: goplasmatic-io
tags:
- Company
- Services Runtime
- Workflows
- Webhook
- Rust
- Open Source
- AI Assisted Development
- Low-Code
website: https://goplasmatic.io/
---
