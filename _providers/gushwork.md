---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Relay is Gushwork''s LLM gateway: an OpenAI-compatible API (chat completions, Responses, embeddings, streaming, stored prompts via /v1/prompts) that routes, observes and controls every LLM call, authen'
  name: Gushwork Relay Gateway API
  slug: relay-gateway
- description: The Relay admin API manages a workspace's providers, routing configs, guardrails, settings, members and admin keys, prompts, cost checks, exports, trash and audit trail. Every route is under /admin/ o
  name: Gushwork Relay Admin API
  slug: relay-admin-api
- baseURL: https://ai.gushwork.org
  baseurl_source: declared
  description: Gushwork API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Gushwork API
  slug: gushwork-api
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/gushwork/rate-limits/gushwork-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gushwork-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gushwork/rules/gushwork-rules.yml
  title: ''
  type: Spectral
  url: rules/gushwork-rules.yml
- group: design
  href: https://artifacts.apis.io/gushwork/json-ld/gushwork-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gushwork-context.jsonld
- group: design
  href: https://artifacts.apis.io/gushwork/vocabulary/gushwork-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gushwork-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gushwork/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gushwork/data-model/gushwork-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gushwork-data-model.yml
- group: design
  href: https://artifacts.apis.io/gushwork/conventions/gushwork-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gushwork-conventions.yml
- group: start
  href: https://artifacts.apis.io/gushwork/sandbox/gushwork-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gushwork-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gushwork/authentication/gushwork-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gushwork-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gushwork/scopes/gushwork-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gushwork-scopes.yml
- group: operate
  href: https://artifacts.apis.io/gushwork/lifecycle/gushwork-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gushwork-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gushwork/lifecycle/gushwork-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gushwork-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gushwork/errors/gushwork-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gushwork-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gushwork/conformance/gushwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gushwork-conformance.yml
- group: other
  href: https://artifacts.apis.io/gushwork/overlays/gushwork-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gushwork-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gushwork/llms/gushwork-relay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gushwork-relay-llms.txt
- group: build
  href: https://artifacts.apis.io/gushwork/mcp/gushwork-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gushwork-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gushwork/mcp/gushwork-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gushwork-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/gushwork/plans/gushwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gushwork-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gushwork/llms/gushwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gushwork-llms.txt
- group: other
  href: https://artifacts.apis.io/gushwork/hosts/gushwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gushwork-hosts.yml
- group: build
  href: https://artifacts.apis.io/gushwork/integrations/gushwork-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gushwork-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gushwork/vendors/gushwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gushwork-vendors.yml
- group: build
  href: https://artifacts.apis.io/gushwork/packages/gushwork-packages.yml
  title: ''
  type: SDKs
  url: packages/gushwork-packages.yml
- group: build
  href: https://artifacts.apis.io/gushwork/packages/gushwork-packages.yml
  title: ''
  type: Packages
  url: packages/gushwork-packages.yml
- group: auth
  href: https://artifacts.apis.io/gushwork/security/gushwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gushwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gushwork.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.gushwork.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gushwork.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.gushwork.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gushwork.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gushwork.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gushwork
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gushwork
- group: other
  title: ''
  type: X
  url: https://x.com/gushwork
- group: company
  title: ''
  type: Careers
  url: https://www.gushwork.ai/careers
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/gushwork.ai/
created: '2026-12-16'
description: Gushwork is an AI growth platform for small and mid-sized businesses in manufacturing, distribution, construction, logistics, commercial, financial and professional services. Its AI agents bring in qualified leads from AI search (answer engine optimization) and paid ads, qualify and follow up on inbound leads and quotes, run outreach, build quotes and invoices, and chase collections and match payments so customers get paid on time. The company operates as Regents Inc (Lewes, Delaware, USA) and Delfin Technologies India Pvt Ltd (Bengaluru, India) and is backed by Lightspeed Venture Partners. No public developer API, API reference or developer portal is published on gushwork.ai.
image: https://www.gushwork.ai/og/home.png
json_schemas:
- name: PostAdminWWorkspaceCallsEncodedCallKeyFeedbackRequest
  property_count: 2
  slug: gushwork-post-admin-wworkspace-calls-encoded-call-key-feedback-request
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: gushwork-post-v1-chat-completions-request
- name: PostV1LogsRequest
  property_count: 5
  slug: gushwork-post-v1-logs-request
- name: PostV1LogsResponse
  property_count: 2
  slug: gushwork-post-v1-logs-response
- name: PostV1PromptsRenderRequest
  property_count: 2
  slug: gushwork-post-v1-prompts-render-request
jsonld:
- class_count: 5
  name: Gushwork Context
  property_count: 13
  slug: gushwork-context
layout: provider
mcp_servers:
- description: Relay is Gushwork's LLM gateway (docs at relay-docs.gushwork.org; console at relay.gushwork.org, with sign-in for verified addresses at gushwork.ai). It ships a read-only remote MCP server at POST htt
  name: Gushwork Relay MCP Server
  slug: gushwork-relay-mcp-server
modified: '2026-12-17'
name: Gushwork
nav: Providers
network: true
overview: 'Gushwork is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Lead Generation, and Marketing.


  The Gushwork catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gushwork''s developer surface includes sandbox, authentication, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Gushwork Plans Pricing
  plan_count: 1
  slug: gushwork-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Gushwork Rate Limits
  slug: gushwork-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Gushwork API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: gushwork-rules
scopes:
- name: Gushwork Scopes
  scope_count: 16
  slug: gushwork-scopes
  summary_line: 16 scopes
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 43.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.08
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.9
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 39.0
    discoverability: 80.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    conformance: first-party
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gushwork Authentication
  slug: gushwork-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Gushwork Domain Security
  slug: gushwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: log-and-score-a-call
  slug: gushwork-log-and-score-a-call
  url: https://artifacts.apis.io/gushwork/skills/gushwork-log-and-score-a-call.md
- name: route-a-chat-completion
  slug: gushwork-route-a-chat-completion
  url: https://artifacts.apis.io/gushwork/skills/gushwork-route-a-chat-completion.md
slug: gushwork
tags:
- Company
- Artificial Intelligence
- AI Agents
- Lead Generation
- Marketing
- Sales Automation
- Invoicing
- Accounts Receivable
- Small Business
website: https://www.gushwork.ai/
---
