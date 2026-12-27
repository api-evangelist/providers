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
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 6
  name: AgentRaaS Agentic Access
  operation_count: 150
  slug: agentraas-io-agentic-access
  summary_line: 150 operations · 80 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Account API from AgentRaaS, for account.
  name: AgentRaaS Account API
  slug: agentraas-io-account-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Agents and services API from AgentRaaS, for agents and services.
  name: AgentRaaS Agents and services API
  slug: agentraas-io-agents-and-services-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Approvals API from AgentRaaS, for approvals.
  name: AgentRaaS Approvals API
  slug: agentraas-io-approvals-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Calling services API from AgentRaaS, for calling services.
  name: AgentRaaS Calling services API
  slug: agentraas-io-calling-services-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Demo and tools API from AgentRaaS, for demo and tools.
  name: AgentRaaS Demo and tools API
  slug: agentraas-io-demo-and-tools-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Monitoring API from AgentRaaS, for monitoring.
  name: AgentRaaS Monitoring API
  slug: agentraas-io-monitoring-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Rules API from AgentRaaS, for rules.
  name: AgentRaaS Rules API
  slug: agentraas-io-rules-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Server admin API from AgentRaaS, for server admin.
  name: AgentRaaS Server admin API
  slug: agentraas-io-server-admin-api
- baseURL: https://agentraas.io
  baseurl_source: declared
  description: The Single sign-on and members API from AgentRaaS, for single sign-on and members.
  name: AgentRaaS Single sign-on and members API
  slug: agentraas-io-single-sign-on-and-members-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/agentraas-io/agentic-access/agentraas-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentraas-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentraas-io/rate-limits/agentraas-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentraas-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentraas-io/plans/agentraas-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentraas-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/rules/agentraas-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentraas-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/vocabulary/agentraas-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentraas-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentraas-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/agentraas-io/cli/agentraas-io-cli.yml
  title: ''
  type: CLI
  url: cli/agentraas-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/agentraas-io/changelog/agentraas-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentraas-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/conventions/agentraas-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentraas-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/conventions/agentraas-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentraas-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/agentraas-io/sandbox/agentraas-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentraas-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/agentraas-io/security/agentraas-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentraas-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentraas-io/authentication/agentraas-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentraas-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/lifecycle/agentraas-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentraas-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/errors/agentraas-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentraas-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentraas-io/conformance/agentraas-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentraas-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentraas-io/overlays/agentraas-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentraas-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agentraas-io/llms/agentraas-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentraas-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agentraas-io/mcp/agentraas-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentraas-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentraas-io/mcp/agentraas-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentraas-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentraas-io/hosts/agentraas-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentraas-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentraas-io/integrations/agentraas-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentraas-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentraas-io/vendors/agentraas-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentraas-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentraas-io/packages/agentraas-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentraas-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentraas-io/packages/agentraas-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentraas-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agentraas.io/status
- group: auth
  title: ''
  type: Security
  url: https://agentraas.io/security
- group: auth
  href: https://artifacts.apis.io/agentraas-io/security/agentraas-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentraas-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentraas.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agentraas.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agentraas.io/guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentraas
- group: commercial
  title: ''
  type: Pricing
  url: https://agentraas.io/cloud
- group: operate
  title: ''
  type: Support
  url: https://agentraas.io/community
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentraas.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentraas.io/privacy
- group: commercial
  title: ''
  type: License
  url: https://agentraas.io/license
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentraas.io/privacy
created: '2026-12-24'
description: AgentRaaS is an open-source reliability layer that sits between AI agents and the APIs they call (payments, refunds, email, CRM, tickets). It makes each agent tool call run exactly once by claiming an atomic Redis dedup slot before forwarding, checks calls against action policies, spend caps and allowed hours, holds risky calls for human approval, keeps an undo log and an audit trail exportable over OpenTelemetry, and works through a webhook, Python and TypeScript SDKs, an n8n node or an MCP gateway. The Community edition is MIT-licensed and self-hosted; AgentRaaS Cloud offers a hosted trial. Listed in the MCP Registry as 'AgentRaaS wrap' (io.github.agentraas/agentraas).
image: https://agentraas.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentraas.io requiring an API key.
  name: AgentRaaS
  slug: agentraas
modified: '2026-12-24'
name: AgentRaaS
nav: Providers
network: true
overview: 'AgentRaaS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Agents and services API, Approvals API, and 6 more. Tagged areas include AI Agents, Idempotency, MCP, Human-in-the-loop, and Audit Logging.


  The AgentRaaS catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentRaaS''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: AgentRaaS Plans Pricing
  plan_count: 4
  slug: agentraas-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 6
  name: AgentRaaS Rate Limits
  slug: agentraas-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: AgentRaaS API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: agentraas-io-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: AgentRaaS Authentication
  slug: agentraas-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: AgentRaaS Domain Security
  slug: agentraas-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgentRaaS Vulnerability Disclosure
  slug: agentraas-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 5
skills:
- name: agentraas-io-connect-agent
  slug: agentraas-io-connect-agent
  url: https://artifacts.apis.io/agentraas-io/skills/agentraas-io-connect-agent.md
- name: agentraas-io-guardrails
  slug: agentraas-io-guardrails
  url: https://artifacts.apis.io/agentraas-io/skills/agentraas-io-guardrails.md
- name: agentraas-io-human-approval
  slug: agentraas-io-human-approval
  url: https://artifacts.apis.io/agentraas-io/skills/agentraas-io-human-approval.md
- name: agentraas-io-resolve-unknown-outcome
  slug: agentraas-io-resolve-unknown-outcome
  url: https://artifacts.apis.io/agentraas-io/skills/agentraas-io-resolve-unknown-outcome.md
- name: agentraas-io-undo-action
  slug: agentraas-io-undo-action
  url: https://artifacts.apis.io/agentraas-io/skills/agentraas-io-undo-action.md
slug: agentraas-io
tags:
- AI Agents
- Idempotency
- MCP
- Human-in-the-loop
- Audit Logging
- Reliability
- Open Source
- Developer Tools
website: https://agentraas.io/
---
