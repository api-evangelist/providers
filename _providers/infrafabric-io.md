---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: InfraFabric Agentic Access
  operation_count: 21
  slug: infrafabric-io-agentic-access
  summary_line: 21 operations · 4 acting
api_count: 3
apis:
- description: Remote MCP server over Streamable HTTP that exposes read-only if-trace tools for checking receipt seals and reading public receipts from any MCP client, with no account or key.
  name: InfraFabric MCP Server
  slug: mcp-server
- description: 'Hosted preview (R0.5) API for governed AI-agent work: smart templates, task creation, checkpoints, evidence-gated closeout, task timelines, tenant-scoped search and adapter-only raw event writes, behi'
  name: Blackboard Governance API
  slug: blackboard-governance-api
- baseURL: https://api.infrafabric.io
  baseurl_source: declared
  description: Public, no key.
  name: InfraFabric Public API
  slug: infrafabric-io-public-api
- baseURL: https://api.infrafabric.io
  baseurl_source: declared
  description: Sandbox only. Needs a read key with the trace.read scope for its project.
  name: InfraFabric Test, requires key API
  slug: infrafabric-io-test-requires-key-api
- baseURL: https://api.infrafabric.io
  baseurl_source: declared
  description: The Trace API from InfraFabric, for trace.
  name: InfraFabric Trace API
  slug: infrafabric-io-trace-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/infrafabric-io/agentic-access/infrafabric-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infrafabric-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/infrafabric-io/rate-limits/infrafabric-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infrafabric-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infrafabric-io/plans/infrafabric-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infrafabric-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/rules/infrafabric-io-rules.yml
  title: ''
  type: Spectral
  url: rules/infrafabric-io-rules.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/json-ld/infrafabric-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infrafabric-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/infrafabric-io/vocabulary/infrafabric-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infrafabric-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/infrafabric-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/data-model/infrafabric-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infrafabric-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/infrafabric-io/cli/infrafabric-io-cli.yml
  title: ''
  type: CLI
  url: cli/infrafabric-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/infrafabric-io/changelog/infrafabric-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infrafabric-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/conventions/infrafabric-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/infrafabric-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/conventions/infrafabric-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infrafabric-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/infrafabric-io/sandbox/infrafabric-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infrafabric-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://if-trace.infrafabric.io/security/
- group: auth
  href: https://artifacts.apis.io/infrafabric-io/security/infrafabric-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infrafabric-io-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/infrafabric-io/lifecycle/infrafabric-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/infrafabric-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/lifecycle/infrafabric-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infrafabric-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/errors/infrafabric-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infrafabric-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infrafabric-io/conformance/infrafabric-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infrafabric-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infrafabric-io/llms/infrafabric-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infrafabric-io-llms.txt
- group: build
  href: https://artifacts.apis.io/infrafabric-io/mcp/infrafabric-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/infrafabric-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/infrafabric-io/well-known/infrafabric-io-if-trace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infrafabric-io-if-trace-security.txt
- group: agent
  href: https://artifacts.apis.io/infrafabric-io/well-known/infrafabric-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infrafabric-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/infrafabric-io/hosts/infrafabric-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/infrafabric-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/infrafabric-io/integrations/infrafabric-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/infrafabric-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/infrafabric-io/authentication/infrafabric-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infrafabric-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infrafabric-io/security/infrafabric-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infrafabric-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infrafabric.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://infrafabric.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://infrafabric.io/developers/index.md
- group: docs
  title: ''
  type: APIReference
  url: https://infrafabric.io/developers/index.md#if-trace-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://if-trace.infrafabric.io/docs/first-check.txt
- group: start
  title: ''
  type: Login
  url: https://infrafabric.io/auth
- group: start
  title: ''
  type: SignUp
  url: https://if-trace.infrafabric.io/console/
- group: operate
  title: ''
  type: Support
  url: https://infrafabric.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://if-trace.infrafabric.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://if-trace.infrafabric.io/privacy/
- group: operate
  title: ''
  type: Roadmap
  url: https://infrafabric.io/developers/index.md#roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.infrafabric.io/blackboard/changelog.html
- group: other
  title: ''
  type: DataResidency
  url: https://if-trace.infrafabric.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://if-trace.infrafabric.io/privacy/
- group: other
  title: ''
  type: ExitAssistance
  url: https://if-trace.infrafabric.io/terms/
created: '2026-12-25'
description: 'InfraFabric builds infrastructure for accountable AI: tools that let people check what AI systems and applications did rather than take it on trust. Its live developer product is IF-Trace, which issues dual-signed (Ed25519 and ML-DSA-87) receipts for what an application or AI agent did and lets anyone verify a receipt without an account, through a public read-only REST API and a remote MCP server at api.infrafabric.io. A private signing API serves workspaces, and the Blackboard Governance API (R0.5 preview) records agent tasks, checkpoints and closeout evidence.'
image: https://if-trace.infrafabric.io/share.png
json_schemas:
- name: 'GET .../histories/{history_id}/entries: one page, oldest first, by position'
  property_count: 5
  slug: infrafabric-io-entries-page-schema-json
- name: 'GET .../histories/{history_id}: count, head, state, gaps and empty places, explicit and never inferred'
  property_count: 9
  slug: infrafabric-io-history-response-schema-json
- name: 'GET .../lists/histories: the histories of one project (F05b); one page, a fixed order, cursor paging'
  property_count: 7
  slug: infrafabric-io-list-histories-schema-json
- name: 'GET .../lists/projects: the projects of this tenant and environment that the viewer holds a role in (F05b); one page, a fixed order, cursor paging'
  property_count: 7
  slug: infrafabric-io-list-projects-schema-json
- name: An operation as the application sees it, with the receipt only when it is committed, counted and whole
  property_count: 6
  slug: infrafabric-io-operation-response-schema-json
- name: ReceiptLookup
  property_count: 11
  slug: infrafabric-io-receipt-lookup
- name: TrustList
  property_count: 5
  slug: infrafabric-io-trust-list
- name: VerifyRequest
  property_count: 5
  slug: infrafabric-io-verify-request
- name: VerifyResult
  property_count: 8
  slug: infrafabric-io-verify-result
- name: 'GET .../whoami: what this credential is and may do here. No secret, no verifier.'
  property_count: 4
  slug: infrafabric-io-whoami-response-schema-json
jsonld:
- class_count: 41
  name: Infrafabric Io Context
  property_count: 90
  slug: infrafabric-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.infrafabric.io over streamable HTTP; 2 tools listed.
  name: InfraFabric MCP server
  slug: infrafabric-mcp
modified: '2026-12-25'
name: InfraFabric
nav: Providers
network: true
overview: 'InfraFabric publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Public API, Test, requires key API, Trace API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Governance, Verification, and Cryptography.


  The InfraFabric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InfraFabric''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: InfraFabric Plans Pricing
  plan_count: 1
  slug: infrafabric-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: InfraFabric Rate Limits
  slug: infrafabric-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: InfraFabric API Rules
  rule_count: 49
  severity_counts:
    error: 35
    hint: 0
    info: 6
    warn: 8
  slug: infrafabric-io-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.56
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 50.0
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
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: InfraFabric Authentication
  slug: infrafabric-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: InfraFabric Domain Security
  slug: infrafabric-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: InfraFabric Vulnerability Disclosure
  slug: infrafabric-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: infrafabric-io-sign-a-record
  slug: infrafabric-io-sign-a-record
  url: https://artifacts.apis.io/infrafabric-io/skills/infrafabric-io-sign-a-record.md
- name: infrafabric-io-verify-a-receipt
  slug: infrafabric-io-verify-a-receipt
  url: https://artifacts.apis.io/infrafabric-io/skills/infrafabric-io-verify-a-receipt.md
slug: infrafabric-io
tags:
- Company
- Artificial Intelligence
- AI Governance
- Verification
- Cryptography
- Post-Quantum Cryptography
- Audit Trails
- MCP
- Agents
website: https://infrafabric.io/
---
