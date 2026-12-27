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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
  score: 41.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://converra.ai/api/v1
  baseurl_source: declared
  description: 'Converra API Reference API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Converra API Reference API
  slug: api-api
- baseURL: https://converra.ai/api/v1
  baseurl_source: declared
  description: 'Converra core API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Converra core API
  slug: core-api
- baseURL: https://converra.ai/api/v1
  baseurl_source: declared
  description: 'Converra Guide API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Converra Guide API
  slug: guide-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/converra-ai/capabilities/converra-ai-capability-edges.yml
  title: Converra Business Capability Map
  type: CapabilityMap
  url: capabilities/converra-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/converra-ai/rate-limits/converra-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/converra-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/converra-ai/plans/converra-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/converra-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/rules/converra-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/converra-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/json-ld/converra-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/converra-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/converra-ai/vocabulary/converra-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/converra-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/converra-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/data-model/converra-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/converra-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/converra-ai/changelog/converra-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/converra-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/conventions/converra-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/converra-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/converra-ai/sandbox/converra-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/converra-ai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://converra.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://converra.ai/trust
- group: auth
  href: https://artifacts.apis.io/converra-ai/authentication/converra-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/converra-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/lifecycle/converra-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/converra-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/errors/converra-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/converra-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/converra-ai/conformance/converra-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/converra-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/converra-ai/overlays/converra-ai-all-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/converra-ai-all-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/converra-ai/llms/converra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/converra-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/converra-ai/mcp/converra-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/converra-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/converra-ai/mcp/converra-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/converra-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/converra-ai/well-known/converra-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/converra-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/converra-ai/well-known/converra-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/converra-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/converra-ai/hosts/converra-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/converra-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/converra-ai/integrations/converra-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/converra-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/converra-ai/vendors/converra-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/converra-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/converra-ai/packages/converra-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/converra-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/converra-ai/packages/converra-ai-packages.yml
  title: ''
  type: Packages
  url: packages/converra-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/converra-ai/security/converra-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/converra-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/converra-ai/security/converra-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/converra-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/converra-ai/security/converra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/converra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://converra.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://converra.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://converra.ai/docs/sdk/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://converra.ai/docs/api/quick-start
- group: operate
  title: ''
  type: Support
  url: https://converra.ai/docs/support
- group: company
  title: ''
  type: Blog
  url: https://converra.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://converra.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/converra
- group: commercial
  title: ''
  type: Pricing
  url: https://converra.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://converra.ai/signup
- group: start
  title: ''
  type: Login
  url: https://converra.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://converra.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://converra.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://converra.ai/status
- group: agent
  title: ''
  type: LLMsTxt
  url: https://converra.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/converra-ai/terms/converra-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/converra-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/converra-ai/privacy/converra-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/converra-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/converra-ai/compliance/converra-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/converra-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/converra-ai/eligibility/converra-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/converra-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/converra-ai/ai-preferences/converra-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/converra-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/converra-ai/data-license/converra-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/converra-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/converra/converra-agent-kit
created: '2026-11-04'
description: 'Converra (converra.ai) runs the autonomous improvement loop for production AI agents: it diagnoses failures at the exact step they occur, generates bounded fixes to prompt and configuration layers, tests them head-to-head in simulation, ships approved changes as a GitHub pull request or direct update, and verifies results from production data with a verdict (verified, not fixed, or confounded). It works across LangSmith, Langfuse, OpenTelemetry and custom stacks, offers an SDK, API and MCP server for coding agents, and has Free, Pro and Enterprise plans. Not to be confused with Convera, the payments company.'
image: https://converra.ai/images/logos/og-logo-full.png
json_schemas:
- name: GetApiV1AgentsAgentAbc123InsightsResponse
  property_count: 1
  slug: converra-ai-get-api-v1-agents-agent-abc123-insights-response
- name: GetApiV1AgentsResponse
  property_count: 1
  slug: converra-ai-get-api-v1-agents-response
- name: GetApiV1DeploymentsImpactResponse
  property_count: 1
  slug: converra-ai-get-api-v1-deployments-impact-response
- name: PostApiV1AgentsRequest
  property_count: 4
  slug: converra-ai-post-api-v1-agents-request
- name: PostApiV1OptimizationsIdGithubPrRequest
  property_count: 4
  slug: converra-ai-post-api-v1-optimizations-id-github-pr-request
- name: PostApiV1OptimizationsRequest
  property_count: 3
  slug: converra-ai-post-api-v1-optimizations-request
- name: PostApiV1RunsIdMessagesRequest
  property_count: 2
  slug: converra-ai-post-api-v1-runs-id-messages-request
- name: PostApiV1RunsRequest
  property_count: 4
  slug: converra-ai-post-api-v1-runs-request
- name: PostApiV1RunsResponse
  property_count: 2
  slug: converra-ai-post-api-v1-runs-response
jsonld:
- class_count: 9
  name: Converra Ai Context
  property_count: 18
  slug: converra-ai-context
layout: provider
mcp_servers:
- description: Converra hosted remote MCP server (Streamable HTTP) for Claude Code, Codex, Cursor and other MCP clients. Tool names and descriptions are as DOCUMENTED on https://converra.ai/docs/mcp/tools; tools/lis
  name: Converra MCP Server
  slug: converra
modified: '2026-11-04'
name: Converra
nav: Providers
network: true
overview: 'Converra is listed with 3 APIs on the [APIs.io](https://apis.io/) network: API Reference API, core API, and Guide API. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Optimization, and LLM Observability.


  The Converra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Converra''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 46 more developer resources.'
plans:
- name: Converra Plans Pricing
  plan_count: 4
  slug: converra-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Converra Rate Limits
  slug: converra-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Converra API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: converra-ai-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 59.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.01
  coverage:
    artifact_dirs: 37
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 62.2
    discoverability: 90.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Converra Authentication
  slug: converra-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Converra Domain Security
  slug: converra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Converra Vulnerability Disclosure
  slug: converra-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Converra Trust Center
  slug: converra-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: log-a-run-and-read-insights
  slug: converra-ai-log-a-run-and-read-insights
  url: https://artifacts.apis.io/converra-ai/skills/converra-ai-log-a-run-and-read-insights.md
- name: optimize-an-agent-and-open-a-pr
  slug: converra-ai-optimize-an-agent-and-open-a-pr
  url: https://artifacts.apis.io/converra-ai/skills/converra-ai-optimize-an-agent-and-open-a-pr.md
- name: verify-deployment-impact
  slug: converra-ai-verify-deployment-impact
  url: https://artifacts.apis.io/converra-ai/skills/converra-ai-verify-deployment-impact.md
slug: converra-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Optimization
- LLM Observability
- Simulation Testing
- Prompt Engineering
- MCP
website: https://converra.ai/
---
