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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 3
  name: Stacktrace Agentic Access
  operation_count: 94
  slug: stacktrace-agentic-access
  summary_line: 94 operations · 35 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: A gateway in front of a company's MCP server that opens it to customers' personal agents. Each tenant at https://<slug>.agents.stacktrace.ai serves an MCP endpoint (/mcp), an OAuth authorization serve
  name: Stacktrace Agent Gateway
  slug: stacktrace-agent-gateway
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Activity API from Stacktrace, for activity.
  name: Stacktrace Activity API
  slug: stacktrace-activity-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Agents API from Stacktrace, for agents.
  name: Stacktrace Agents API
  slug: stacktrace-agents-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Assets API from Stacktrace, for assets.
  name: Stacktrace Assets API
  slug: stacktrace-assets-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Boms API from Stacktrace, for boms.
  name: Stacktrace Boms API
  slug: stacktrace-boms-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Bootstrap Status API from Stacktrace, for bootstrap status.
  name: Stacktrace Bootstrap Status API
  slug: stacktrace-bootstrap-status-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Catalog API from Stacktrace, for catalog.
  name: Stacktrace Catalog API
  slug: stacktrace-catalog-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Collector Tokens API from Stacktrace, for collector tokens.
  name: Stacktrace Collector Tokens API
  slug: stacktrace-collector-tokens-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Composition Exposures API from Stacktrace, for composition exposures.
  name: Stacktrace Composition Exposures API
  slug: stacktrace-composition-exposures-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Cost API from Stacktrace, for cost.
  name: Stacktrace Cost API
  slug: stacktrace-cost-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Decisions API from Stacktrace, for decisions.
  name: Stacktrace Decisions API
  slug: stacktrace-decisions-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Detect Runs API from Stacktrace, for detect runs.
  name: Stacktrace Detect Runs API
  slug: stacktrace-detect-runs-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Detection Groups API from Stacktrace, for detection groups.
  name: Stacktrace Detection Groups API
  slug: stacktrace-detection-groups-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Detections API from Stacktrace, for detections.
  name: Stacktrace Detections API
  slug: stacktrace-detections-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Exports API from Stacktrace, for exports.
  name: Stacktrace Exports API
  slug: stacktrace-exports-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The feedback API from Stacktrace, for feedback.
  name: Stacktrace Feedback API
  slug: stacktrace-feedback-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Findings API from Stacktrace, for findings.
  name: Stacktrace Findings API
  slug: stacktrace-findings-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Healthz API from Stacktrace, for healthz.
  name: Stacktrace Healthz API
  slug: stacktrace-healthz-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Hydrant API from Stacktrace, for hydrant.
  name: Stacktrace Hydrant API
  slug: stacktrace-hydrant-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The instrumentation API from Stacktrace, for instrumentation.
  name: Stacktrace Instrumentation API
  slug: stacktrace-instrumentation-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The integrations API from Stacktrace, for integrations.
  name: Stacktrace Integrations API
  slug: stacktrace-integrations-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Inventory API from Stacktrace, for inventory.
  name: Stacktrace Inventory API
  slug: stacktrace-inventory-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The license API from Stacktrace, for license.
  name: Stacktrace License API
  slug: stacktrace-license-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Me API from Stacktrace, for me.
  name: Stacktrace Me API
  slug: stacktrace-me-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The ops API from Stacktrace, for ops.
  name: Stacktrace Ops API
  slug: stacktrace-ops-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Org API from Stacktrace, for org.
  name: Stacktrace Org API
  slug: stacktrace-org-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Policy API from Stacktrace, for policy.
  name: Stacktrace Policy API
  slug: stacktrace-policy-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Provisioning API from Stacktrace, for provisioning.
  name: Stacktrace Provisioning API
  slug: stacktrace-provisioning-api
- baseURL: https://api.stacktrace.ai
  baseurl_source: declared
  description: The Usage API from Stacktrace, for usage.
  name: Stacktrace Usage API
  slug: stacktrace-usage-api
artifact_total: 48
common:
- group: agent
  href: https://artifacts.apis.io/stacktrace/agentic-access/stacktrace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stacktrace-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stacktrace/rate-limits/stacktrace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stacktrace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stacktrace/plans/stacktrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stacktrace-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/rules/stacktrace-rules.yml
  title: ''
  type: Spectral
  url: rules/stacktrace-rules.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/json-ld/stacktrace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stacktrace-context.jsonld
- group: design
  href: https://artifacts.apis.io/stacktrace/vocabulary/stacktrace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stacktrace-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stacktrace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/data-model/stacktrace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stacktrace-data-model.yml
- group: build
  href: https://artifacts.apis.io/stacktrace/cli/stacktrace-cli.yml
  title: ''
  type: CLI
  url: cli/stacktrace-cli.yml
- group: operate
  href: https://artifacts.apis.io/stacktrace/changelog/stacktrace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stacktrace-changelog.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/conventions/stacktrace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stacktrace-conventions.yml
- group: start
  href: https://artifacts.apis.io/stacktrace/sandbox/stacktrace-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stacktrace-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/stacktrace/authentication/stacktrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stacktrace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stacktrace/scopes/stacktrace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stacktrace-scopes.yml
- group: operate
  href: https://artifacts.apis.io/stacktrace/lifecycle/stacktrace-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/stacktrace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/lifecycle/stacktrace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stacktrace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/errors/stacktrace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stacktrace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stacktrace/conformance/stacktrace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stacktrace-conformance.yml
- group: other
  href: https://artifacts.apis.io/stacktrace/overlays/stacktrace-fleet-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stacktrace-fleet-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stacktrace/llms/stacktrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stacktrace-llms.txt
- group: other
  href: https://artifacts.apis.io/stacktrace/hosts/stacktrace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stacktrace-hosts.yml
- group: build
  href: https://artifacts.apis.io/stacktrace/integrations/stacktrace-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stacktrace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stacktrace/vendors/stacktrace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stacktrace-vendors.yml
- group: build
  href: https://artifacts.apis.io/stacktrace/packages/stacktrace-packages.yml
  title: ''
  type: SDKs
  url: packages/stacktrace-packages.yml
- group: build
  href: https://artifacts.apis.io/stacktrace/packages/stacktrace-packages.yml
  title: ''
  type: Packages
  url: packages/stacktrace-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stacktrace.ai/self-hosted/reference/
- group: auth
  href: https://artifacts.apis.io/stacktrace/security/stacktrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacktrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stacktrace.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stacktrace.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stacktrace.ai/try-it/
- group: start
  title: ''
  type: Sandbox
  url: https://stacktrace.ai/playground/
- group: operate
  title: ''
  type: Support
  url: https://docs.stacktrace.ai/self-hosted/support/
- group: company
  title: ''
  type: Blog
  url: https://stacktrace.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://stacktrace.ai/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.stacktrace.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/open-agent-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stacktrace.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stacktrace.ai/privacy/
- group: company
  title: ''
  type: About
  url: https://stacktrace.ai/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stacktrace-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/stacktrace_ai
created: '2026-12-23'
description: Stacktrace (Stacktrace AI, Inc.) builds real-time steering and guardrails for AI agents. Stacktrace Fleet reads every tool call that coding agents such as Claude Code, Codex, Cursor and Devin make, steers agents off risky calls and blocks unsafe ones before they run, while Stacktrace Agent Gateway applies the same controls to a company's customers' personal agents. It is offered as a hosted app and a self-hosted install, with open-source agent security projects published under the open-agent-security GitHub organization. Backed by Y Combinator.
image: https://stacktrace.ai/logo-512.png
json_schemas:
- name: AgentRow
  property_count: 19
  slug: stacktrace-agent-row
- name: DetectRunUpload
  property_count: 10
  slug: stacktrace-detect-run-upload
- name: DetectionDetail
  property_count: 41
  slug: stacktrace-detection-detail
- name: FleetFindingDetail
  property_count: 30
  slug: stacktrace-fleet-finding-detail
- name: UsageUpload
  property_count: 13
  slug: stacktrace-usage-upload
- name: UsageViewResponse
  property_count: 27
  slug: stacktrace-usage-view-response
jsonld:
- class_count: 120
  name: Stacktrace Context
  property_count: 323
  slug: stacktrace-context
layout: provider
modified: '2026-12-23'
name: Stacktrace
nav: Providers
network: true
overview: 'Stacktrace publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Activity API, Agents API, Assets API, and 26 more. Tagged areas include Company, AI Agents, Agent Security, Guardrails, and Coding Agents.


  The Stacktrace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stacktrace''s developer surface includes CLI, changelog, sandbox, authentication, API reference, documentation, getting-started guide, and 34 more developer resources.'
plans:
- name: Stacktrace Plans Pricing
  plan_count: 3
  slug: stacktrace-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Stacktrace Rate Limits
  slug: stacktrace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Stacktrace API Rules
  rule_count: 41
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 11
  slug: stacktrace-rules
scopes:
- name: Stacktrace Scopes
  scope_count: 2
  slug: stacktrace-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.56
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.9
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 45.2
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
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stacktrace Authentication
  slug: stacktrace-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Stacktrace Domain Security
  slug: stacktrace-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: export-fleet-data
  slug: stacktrace-export-fleet-data
  url: https://artifacts.apis.io/stacktrace/skills/stacktrace-export-fleet-data.md
- name: manage-hydrant-rules
  slug: stacktrace-manage-hydrant-rules
  url: https://artifacts.apis.io/stacktrace/skills/stacktrace-manage-hydrant-rules.md
- name: review-agent-component-catalog
  slug: stacktrace-review-agent-component-catalog
  url: https://artifacts.apis.io/stacktrace/skills/stacktrace-review-agent-component-catalog.md
- name: rotate-collector-tokens
  slug: stacktrace-rotate-collector-tokens
  url: https://artifacts.apis.io/stacktrace/skills/stacktrace-rotate-collector-tokens.md
- name: triage-agent-findings
  slug: stacktrace-triage-agent-findings
  url: https://artifacts.apis.io/stacktrace/skills/stacktrace-triage-agent-findings.md
slug: stacktrace
tags:
- Company
- AI Agents
- Agent Security
- Guardrails
- Coding Agents
- MCP
- Policy Enforcement
- Y Combinator
website: https://stacktrace.ai
---
