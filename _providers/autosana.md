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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://backend.autosana.ai
  baseurl_source: declared
  description: REST API for programmatically managing Autosana apps and builds, test suites, flows, labels, hooks, environments and environment variables, team members and API keys, triggering and polling test runs,
  name: Autosana API
  slug: autosana-api
- description: Remote Model Context Protocol server that lets AI assistants and coding agents (Claude, Cursor, Codex, Devin and others) create, run and debug Autosana flows, suites, folders, hooks, labels, automatio
  name: Autosana MCP Server
  slug: autosana-mcp-server
artifact_total: 21
asyncapis:
- description: ''
  name: Autosana Webhooks
  slug: autosana-webhooks
common:
- group: other
  href: https://artifacts.apis.io/autosana/capabilities/autosana-capability-edges.yml
  title: Autosana Business Capability Map
  type: CapabilityMap
  url: capabilities/autosana-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autosana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/autosana/mcp/autosana-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autosana-tool-crosswalk.yml
- group: start
  title: ''
  type: Sandbox
  url: https://autosana.ai/learn/sandbox
- group: operate
  href: https://artifacts.apis.io/autosana/rate-limits/autosana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autosana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autosana/plans/autosana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autosana-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autosana/rules/autosana-rules.yml
  title: ''
  type: Spectral
  url: rules/autosana-rules.yml
- group: design
  href: https://artifacts.apis.io/autosana/json-ld/autosana-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autosana-context.jsonld
- group: design
  href: https://artifacts.apis.io/autosana/vocabulary/autosana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autosana-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/autosana/asyncapi/autosana-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autosana-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autosana/data-model/autosana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autosana-data-model.yml
- group: build
  href: https://artifacts.apis.io/autosana/cli/autosana-cli.yml
  title: ''
  type: CLI
  url: cli/autosana-cli.yml
- group: operate
  href: https://artifacts.apis.io/autosana/changelog/autosana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autosana-changelog.yml
- group: design
  href: https://artifacts.apis.io/autosana/conventions/autosana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autosana-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://autosana.ai/security
- group: auth
  href: https://artifacts.apis.io/autosana/authentication/autosana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autosana-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.autosana.ai/
- group: design
  href: https://artifacts.apis.io/autosana/lifecycle/autosana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autosana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autosana/errors/autosana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autosana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autosana/conformance/autosana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autosana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autosana/llms/autosana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autosana-llms.txt
- group: other
  href: https://artifacts.apis.io/autosana/a2a/autosana-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/autosana-a2a.yml
- group: agent
  href: https://artifacts.apis.io/autosana/mcp/autosana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autosana-mcp.yml
- group: auth
  href: https://artifacts.apis.io/autosana/well-known/autosana-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autosana-security.txt
- group: agent
  href: https://artifacts.apis.io/autosana/well-known/autosana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autosana-well-known.yml
- group: other
  href: https://artifacts.apis.io/autosana/hosts/autosana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autosana-hosts.yml
- group: build
  href: https://artifacts.apis.io/autosana/integrations/autosana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autosana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autosana/vendors/autosana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autosana-vendors.yml
- group: build
  href: https://artifacts.apis.io/autosana/packages/autosana-packages.yml
  title: ''
  type: SDKs
  url: packages/autosana-packages.yml
- group: build
  href: https://artifacts.apis.io/autosana/packages/autosana-packages.yml
  title: ''
  type: Packages
  url: packages/autosana-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://autosana.ai/security
- group: auth
  href: https://artifacts.apis.io/autosana/security/autosana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autosana-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autosana/security/autosana-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autosana-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autosana/security/autosana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autosana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autosana.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.autosana.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.autosana.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.autosana.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://autosana.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Autosana
- group: commercial
  title: ''
  type: Pricing
  url: https://autosana.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://autosana.ai/signup
- group: start
  title: ''
  type: Login
  url: https://autosana.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://autosana.ai/product-updates
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autosana/
created: '2026-12-09'
description: 'Autosana is a Y Combinator-backed AI end-to-end testing platform: teams describe user journeys in natural language and an agent runs them on iOS simulators, Android emulators, real phones and web browsers, with self-healing tests, run caching, hooks, environments and code-managed flows. It exposes a REST API at backend.autosana.ai (X-API-Key auth) for apps, suites, flows, labels, runs, hooks, environment variables, members, usage and build uploads, a remote OAuth MCP server at mcp.autosana.ai, a Python CLI, signed batch-completion webhooks, and cloud device sandboxes for coding agents.'
image: https://autosana.ai/link-preview.png
json_schemas:
- name: GetApiV1EnvironmentsResponse
  property_count: 2
  slug: autosana-get-api-v1-environments-response
- name: GetApiV1HooksResponse
  property_count: 2
  slug: autosana-get-api-v1-hooks-response
- name: GetApiV1RunsRunUuid1Response
  property_count: 20
  slug: autosana-get-api-v1-runs-run-uuid1-response
- name: GetApiV1RunsSearchResponse
  property_count: 13
  slug: autosana-get-api-v1-runs-search-response
- name: GetApiV1RunsStatusResponse
  property_count: 9
  slug: autosana-get-api-v1-runs-status-response
- name: GetApiV1UsageRunsResponse
  property_count: 2
  slug: autosana-get-api-v1-usage-runs-response
jsonld:
- class_count: 61
  name: Autosana Context
  property_count: 88
  slug: autosana-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.autosana.ai over streamable HTTP requiring OAuth; 66 tools listed.
  name: Autosana MCP Server
  slug: autosana-mcp-server
modified: '2026-12-09'
name: Autosana
nav: Providers
network: true
overview: 'Autosana is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, End-to-End Testing, Mobile Testing, and Quality Assurance.


  The Autosana catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Autosana''s developer surface includes sandbox, CLI, changelog, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: Autosana Plans Pricing
  plan_count: 3
  slug: autosana-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Autosana Rate Limits
  slug: autosana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Autosana API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: autosana-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 54.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.99
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 69.0
  previous_composite: 56.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Autosana Authentication
  slug: autosana-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Autosana Domain Security
  slug: autosana-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Autosana Vulnerability Disclosure
  slug: autosana-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Autosana Trust Center
  slug: autosana-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: autosana-author-suite-and-flows
  slug: autosana-author-suite-and-flows
  url: https://artifacts.apis.io/autosana/skills/autosana-author-suite-and-flows.md
- name: autosana-triage-failed-runs
  slug: autosana-triage-failed-runs
  url: https://artifacts.apis.io/autosana/skills/autosana-triage-failed-runs.md
- name: autosana-upload-build-and-run-flows
  slug: autosana-upload-build-and-run-flows
  url: https://artifacts.apis.io/autosana/skills/autosana-upload-build-and-run-flows.md
slug: autosana
tags:
- Company
- Testing
- End-to-End Testing
- Mobile Testing
- Quality Assurance
- Artificial Intelligence
- MCP
- CI/CD
website: https://autosana.ai
---
