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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ChiefLab Agentic Access
  operation_count: 23
  slug: chieflab-io-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.chieflab.io
  baseurl_source: declared
  description: Connector OAuth + snapshot read.
  name: ChiefLab Connectors API
  slug: chieflab-io-connectors-api
- baseURL: https://api.chieflab.io
  baseurl_source: declared
  description: P10 multi-agent GTM runs (eight specialized agents).
  name: ChiefLab GTM API
  slug: chieflab-io-gtm-api
- baseURL: https://api.chieflab.io
  baseurl_source: declared
  conformant_ops: 0
  description: Primary AI-agent entry point. JSON-RPC 2.0 over HTTP.
  name: ChiefLab MCP API
  slug: chieflab-io-mcp-api
- baseURL: https://api.chieflab.io
  baseurl_source: declared
  conformant_ops: 0
  description: No-auth endpoints — sandbox launch, agent-first signup, health.
  name: ChiefLab Public API
  slug: chieflab-io-public-api
- baseURL: https://api.chieflab.io
  baseurl_source: declared
  description: Marketing runs and approval surface.
  name: ChiefLab Runs API
  slug: chieflab-io-runs-api
- baseURL: https://api.chieflab.io
  baseurl_source: declared
  conformant_ops: 0
  description: Workspace metadata, usage, audit.
  name: ChiefLab Workspace API
  slug: chieflab-io-workspace-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/chieflab-io/capabilities/chieflab-io-capability-edges.yml
  title: ChiefLab Business Capability Map
  type: CapabilityMap
  url: capabilities/chieflab-io-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/chieflab-io/integrations/chieflab-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chieflab-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/chieflab-io/agentic-access/chieflab-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chieflab-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chieflab-io/rate-limits/chieflab-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chieflab-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chieflab-io/plans/chieflab-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chieflab-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/rules/chieflab-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chieflab-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/vocabulary/chieflab-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chieflab-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chieflab-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/chieflab-io/cli/chieflab-io-cli.yml
  title: ''
  type: CLI
  url: cli/chieflab-io-cli.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/conventions/chieflab-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chieflab-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/conventions/chieflab-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chieflab-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/chieflab-io/sandbox/chieflab-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chieflab-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://chieflab.io/security
- group: operate
  href: https://artifacts.apis.io/chieflab-io/lifecycle/chieflab-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chieflab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/lifecycle/chieflab-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chieflab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/errors/chieflab-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chieflab-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/errors/chieflab-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chieflab-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chieflab-io/conformance/chieflab-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chieflab-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/chieflab-io/overlays/chieflab-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chieflab-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chieflab-io/llms/chieflab-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chieflab-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chieflab-io/mcp/chieflab-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chieflab-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chieflab-io/mcp/chieflab-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chieflab-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chieflab-io/well-known/chieflab-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chieflab-io-security.txt
- group: auth
  href: https://artifacts.apis.io/chieflab-io/well-known/chieflab-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chieflab-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/chieflab-io/well-known/chieflab-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chieflab-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chieflab-io/hosts/chieflab-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chieflab-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chieflab-io/vendors/chieflab-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chieflab-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chieflab-io/packages/chieflab-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chieflab-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chieflab-io/packages/chieflab-io-packages.yml
  title: ''
  type: Packages
  url: packages/chieflab-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/chieflab-io/authentication/chieflab-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chieflab-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chieflab-io/security/chieflab-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chieflab-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chieflab-io/security/chieflab-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chieflab-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chieflab-io/security/chieflab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chieflab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chieflab.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chieflab.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://chieflab.io/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://chieflab.io/docs/mcp-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://chieflab.io/pricing
- group: start
  title: ''
  type: Login
  url: https://chieflab.io/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chieflab.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chieflab.io/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://chieflab.io/security
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chieflab.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/chieflab-io/terms/chieflab-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chieflab-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chieflab-io/privacy/chieflab-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chieflab-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chieflab-io/compliance/chieflab-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chieflab-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/chieflab-io/eligibility/chieflab-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chieflab-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chieflab-io/ai-preferences/chieflab-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chieflab-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chieflab-io/data-license/chieflab-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chieflab-io-data-license.yml
created: '2026-11-03'
description: 'ChiefLab (chieflab.io) builds execution loops for agent-built companies: it gets users for products built with AI agents by choosing a daily growth move, drafting the post and assets, gating it on human approval, recording proof, measuring the result (e.g. Hacker News, Reddit, X, LinkedIn) and proposing the next action. It is distributed as a hosted MCP server at api.chieflab.io/api/mcp, an OpenAPI-described HTTP API, and npm packages @chieflab/cli, @chieflab/mcp-server and @chieflab/sdk, alongside an open MIT-licensed launch contract spec (v0.1). Its terms are governed by the laws of Singapore.'
image: https://chieflab.io/og-image.png?v=2
layout: provider
mcp_servers:
- description: Official hosted ChiefLab MCP server (JSON-RPC 2.0 over HTTP). tools/list, initialize, resources/list, resources/templates/list and prompts/list are public; tools/call requires a bearer API key (clp_<e
  name: ChiefLab MCP Server
  slug: chieflab-mcp-server
modified: '2026-11-03'
name: ChiefLab
nav: Providers
network: true
overview: 'ChiefLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Connectors API, GTM API, MCP API, and 3 more. Tagged areas include AI Agents, Growth Marketing, MCP, Product Launch, and Marketing Automation.


  The ChiefLab catalog on APIs.io includes 1 Spectral governance ruleset.


  ChiefLab''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, API reference, pricing, and 42 more developer resources.'
plans:
- name: ChiefLab Plans Pricing
  plan_count: 4
  slug: chieflab-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: ChiefLab Rate Limits
  slug: chieflab-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ChiefLab API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: chieflab-io-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.27
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 52.2
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chieflab-io/chieflab-io-2026-12-08T195923.png
security:
- kind: authentication
  name: ChiefLab Authentication
  slug: chieflab-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ChiefLab Domain Security
  slug: chieflab-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ChiefLab Vulnerability Disclosure
  slug: chieflab-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ChiefLab Trust Center
  slug: chieflab-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: chieflab-io-approve-and-execute-actions
  slug: chieflab-io-approve-and-execute-actions
  url: https://artifacts.apis.io/chieflab-io/skills/chieflab-io-approve-and-execute-actions.md
- name: chieflab-io-connect-a-channel
  slug: chieflab-io-connect-a-channel
  url: https://artifacts.apis.io/chieflab-io/skills/chieflab-io-connect-a-channel.md
- name: chieflab-io-review-a-launch-run
  slug: chieflab-io-review-a-launch-run
  url: https://artifacts.apis.io/chieflab-io/skills/chieflab-io-review-a-launch-run.md
slug: chieflab-io
tags:
- AI Agents
- Growth Marketing
- MCP
- Product Launch
- Marketing Automation
- Approval Workflows
- Developer Tools
website: https://chieflab.io/
---
