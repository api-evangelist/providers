---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 10
  name: MCTL Agentic Access
  operation_count: 196
  slug: mctl-ai-agentic-access
  summary_line: 196 operations · 102 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP connector for AI course and certification practice and mock exams, listed in MCTL's agents.json directory as "Academy catalog" (https://academy.mctl.ai/mcp) and "Academy progress" (https://
  name: MCTL Academy MCP
  slug: academy
- description: Unofficial Telegram MCP connector from MCTL for searching chats and drafting replies, listed in agents.json at https://tg.mctl.ai/mcp. No REST contract is published.
  name: Telegram MCP
  slug: telegram
- description: MCTL MCP connector for exploring a sample of getmatch IT job listings, listed in agents.json at https://jf.mctl.ai/mcp. No REST contract is published.
  name: Job Feed MCP
  slug: job-feed
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: actionapproval/v1 durable single-use approvals of runtime agent side effects (mctl-api#366)
  name: MCTL Action Approvals API
  slug: mctl-ai-action-approvals-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: mctl-agents AgentManifest versions, releases, and promote/rollback
  name: MCTL Agent Registry API
  slug: mctl-ai-agent-registry-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: The Assistant Catalog API from MCTL, for assistant catalog.
  name: MCTL Assistant Catalog API
  slug: mctl-ai-assistant-catalog-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Audit log
  name: MCTL Audit API
  slug: mctl-ai-audit-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Agent Connect collaboration REST API (connect.mctl.ai only)
  name: MCTL Collab API
  slug: mctl-ai-collab-api
- baseURL: https://alice.mctl.ai
  baseurl_source: declared
  description: The Command API from MCTL, for command.
  name: MCTL Command API
  slug: mctl-ai-command-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: ADR 020 commerce ledger — terms, quotes, invocation records, receipts and history (mctl-api#547); tenant budgets, holds and the simulated PaymentAuthorizer (mctl-api#548)
  name: MCTL Commerce API
  slug: mctl-ai-commerce-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: The Deploy API from MCTL, for deploy.
  name: MCTL Deploy API
  slug: mctl-ai-deploy-api
- baseURL: https://alice.mctl.ai
  baseurl_source: declared
  description: The Devices API from MCTL, for devices.
  name: MCTL Devices API
  slug: mctl-ai-devices-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: API documentation endpoints
  name: MCTL Docs API
  slug: mctl-ai-docs-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: The Evidence API from MCTL, for evidence.
  name: MCTL Evidence API
  slug: mctl-ai-evidence-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Glovo pilot administration and the synthetic connection routes (default OFF)
  name: MCTL Glovo API
  slug: mctl-ai-glovo-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: The Glovo join facade routes (contract glovo-facade-mctl-api/v1alpha1; default OFF, GLOVO_JOIN_ENABLED)
  name: MCTL Glovo Join API
  slug: mctl-ai-glovojoin-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Health and readiness probes
  name: MCTL Health API
  slug: mctl-ai-health-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: 'The caller''s resolved identity (mctl-api#376): the actor that authenticated, the subject it acts for on a delegated or relayed request, and the grant and agent run binding it.'
  name: MCTL Identity API
  slug: mctl-ai-identity-api
- baseURL: https://alice.mctl.ai
  baseurl_source: declared
  description: The Media API from MCTL, for media.
  name: MCTL Media API
  slug: mctl-ai-media-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Platform operation registry and execution
  name: MCTL Operations API
  slug: mctl-ai-operations-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Platform-wide skill catalog and tenant bindings
  name: MCTL Platform Skills API
  slug: mctl-ai-platform-skills-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: GitHub repository discovery
  name: MCTL Repos API
  slug: mctl-ai-repos-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Resource quota monitoring
  name: MCTL Resources API
  slug: mctl-ai-resources-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Read-only roadmap publication (epic status and ready work items)
  name: MCTL Roadmap API
  slug: mctl-ai-roadmap-api
- baseURL: https://alice.mctl.ai
  baseurl_source: declared
  description: The Say API from MCTL, for say.
  name: MCTL Say API
  slug: mctl-ai-say-api
- baseURL: https://alice.mctl.ai
  baseurl_source: declared
  description: The Scenarios API from MCTL, for scenarios.
  name: MCTL Scenarios API
  slug: mctl-ai-scenarios-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: SecurityFinding v1 durable store — findings, occurrences, observations, remediation attempts and verifications (mctl-api#774, docs/security-findings.md)
  name: MCTL Security Findings API
  slug: mctl-ai-securityfindings-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Service deployment and monitoring
  name: MCTL Services API
  slug: mctl-ai-services-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Verified links between surface-native identities and human principals (mctl-api#350). A surface principal (`surface:telegram`, `surface:portal`) calling a relay route names the end user in the `X-MCTL
  name: MCTL Surface Identity API
  slug: mctl-ai-surface-identity-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Team workspace management
  name: MCTL Tenants API
  slug: mctl-ai-tenants-api
- baseURL: https://alice.mctl.ai
  baseurl_source: declared
  description: The Volume API from MCTL, for volume.
  name: MCTL Volume API
  slug: mctl-ai-volume-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Signed inbound webhooks
  name: MCTL Webhooks API
  slug: mctl-ai-webhooks-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: workitem/v1 durable work across surfaces (docs/work-context-contract.md)
  name: MCTL Work Items API
  slug: mctl-ai-work-items-api
- baseURL: https://api.mctl.ai
  baseurl_source: declared
  description: Argo Workflow status
  name: MCTL Workflows API
  slug: mctl-ai-workflows-api
artifact_total: 56
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://api.mctl.ai/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://alice.mctl.ai/mcp
- group: agent
  href: https://artifacts.apis.io/mctl-ai/agentic-access/mctl-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mctl-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mctl-ai/rate-limits/mctl-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mctl-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/rules/mctl-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mctl-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/json-ld/mctl-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mctl-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mctl-ai/vocabulary/mctl-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mctl-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mctl-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/data-model/mctl-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mctl-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/mctl-ai/cli/mctl-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mctl-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/mctl-ai/changelog/mctl-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mctl-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/conventions/mctl-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mctl-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/conventions/mctl-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mctl-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mctl-ai/scopes/mctl-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mctl-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mctl-ai/lifecycle/mctl-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mctl-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/lifecycle/mctl-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mctl-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/errors/mctl-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mctl-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/errors/mctl-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mctl-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mctl-ai/conformance/mctl-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mctl-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mctl-ai/overlays/mctl-ai-alice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mctl-ai-alice-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mctl-ai/llms/mctl-ai-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mctl-ai-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/mctl-ai/llms/mctl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mctl-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/mctl-ai/mcp/mctl-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mctl-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mctl-ai/well-known/mctl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mctl-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mctl-ai/hosts/mctl-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mctl-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/mctl-ai/integrations/mctl-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mctl-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mctl-ai/vendors/mctl-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mctl-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mctl-ai/packages/mctl-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/mctl-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/mctl-ai/packages/mctl-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mctl-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mctl.ai`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mctl.ai/api/index.md
- group: auth
  href: https://artifacts.apis.io/mctl-ai/authentication/mctl-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mctl-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mctl-ai/security/mctl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mctl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mctl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mctl.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mctl.ai/guides/deploy-first-app
- group: operate
  title: ''
  type: Support
  url: https://mctl.ai/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mctlhq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mctl.ai/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.mctl.ai/
created: '2026-12-24'
description: 'MCTL (mctl.ai) builds MCP apps that connect an AI assistant to everyday services: an unofficial Telegram connector for searching chats and drafting replies, Alice MCP for controlling a Yandex Station smart speaker (beta), Job Feed for exploring a sample of getmatch IT job listings, and MCTL Academy for AI course and certification practice and mock exams, each exposed as a remote custom MCP connector. MCTL also documents a workspace platform for connecting an assistant, deploying apps, previews and troubleshooting services, and publishes an llms.txt and an agents.json MCP directory.'
image: https://mctl.ai/img/mctl-room-v2.jpg
json_schemas:
- name: ActionApprovalRequest
  property_count: 40
  slug: mctl-ai-action-approval-request
- name: CollabInboxRequest
  property_count: 25
  slug: mctl-ai-collab-inbox-request
- name: CommerceInvocation
  property_count: 36
  slug: mctl-ai-commerce-invocation
- name: CommerceReceipt
  property_count: 33
  slug: mctl-ai-commerce-receipt
- name: EvidenceEnvelope
  property_count: 15
  slug: mctl-ai-evidence-envelope
- name: ExecutionRequest
  property_count: 21
  slug: mctl-ai-execution-request
jsonld:
- class_count: 120
  name: Mctl Ai Context
  property_count: 411
  slug: mctl-ai-context
layout: provider
mcp_servers:
- description: ''
  name: MCTL MCP Server
  slug: mcp
- description: ''
  name: MCTL MCP Server
  slug: mcp-2
- description: ''
  name: Academy catalog
  slug: academy-catalog
- description: ''
  name: Academy progress
  slug: academy-progress
- description: ''
  name: MCTL MCP Server
  slug: mcp-3
- description: ''
  name: MCTL MCP Server
  slug: mcp-4
modified: '2026-12-24'
name: MCTL
nav: Providers
network: true
overview: 'MCTL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Action Approvals API, Agent Registry API, Assistant Catalog API, and 31 more. Tagged areas include Company, MCP, AI Assistant, AI Agents, and Telegram.


  The MCTL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCTL''s developer surface includes CLI, changelog, API reference, authentication, documentation, getting-started guide, support, and 33 more developer resources.'
plans:
- name: MCTL Plans Pricing
  plan_count: 0
  slug: mctl-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: MCTL Rate Limits
  slug: mctl-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: MCTL API Rules
  rule_count: 50
  severity_counts:
    error: 30
    hint: 0
    info: 5
    warn: 15
  slug: mctl-ai-rules
scopes:
- name: MCTL Scopes
  scope_count: 1
  slug: mctl-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 55.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.45
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 75.9
    developer_ergonomics: 71.5
    discoverability: 75.0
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
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: MCTL Authentication
  slug: mctl-ai-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: MCTL Domain Security
  slug: mctl-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: run-a-smart-home-scenario
  slug: mctl-ai-run-a-smart-home-scenario
  url: https://artifacts.apis.io/mctl-ai/skills/mctl-ai-run-a-smart-home-scenario.md
- name: speak-and-control-a-yandex-station
  slug: mctl-ai-speak-and-control-a-yandex-station
  url: https://artifacts.apis.io/mctl-ai/skills/mctl-ai-speak-and-control-a-yandex-station.md
slug: mctl-ai
tags:
- Company
- MCP
- AI Assistant
- AI Agents
- Telegram
- Smart Home
- Education
- Job
website: https://mctl.ai/
---
