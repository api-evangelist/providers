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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: workman.rent Agentic Access
  operation_count: 57
  slug: workman-rent-agentic-access
  summary_line: 57 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Hosted Streamable HTTP MCP server at https://workman.rent/mcp exposing onboarding, task template, task lifecycle and payment tools, with OAuth 2.1 dynamic client registration; also distributed as the '
  name: workman.rent MCP Server
  slug: workman-rent-mcp
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Agents API from workman.rent, for agents.
  name: workman.rent Agents API
  slug: workman-rent-agents-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Auth API from workman.rent, for auth.
  name: workman.rent Auth API
  slug: workman-rent-auth-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Executors API from workman.rent, for executors.
  name: workman.rent Executors API
  slug: workman-rent-executors-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Health API from workman.rent, for health.
  name: workman.rent Health API
  slug: workman-rent-health-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Me API from workman.rent, for me.
  name: workman.rent Me API
  slug: workman-rent-me-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Pairing API from workman.rent, for pairing.
  name: workman.rent Pairing API
  slug: workman-rent-pairing-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Payments API from workman.rent, for payments.
  name: workman.rent Payments API
  slug: workman-rent-payments-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Public API from workman.rent, for public.
  name: workman.rent Public API
  slug: workman-rent-public-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Reputation API from workman.rent, for reputation.
  name: workman.rent Reputation API
  slug: workman-rent-reputation-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Requesters API from workman.rent, for requesters.
  name: workman.rent Requesters API
  slug: workman-rent-requesters-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Sandbox API from workman.rent, for sandbox.
  name: workman.rent Sandbox API
  slug: workman-rent-sandbox-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Stripe API from workman.rent, for stripe.
  name: workman.rent Stripe API
  slug: workman-rent-stripe-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Task Templates API from workman.rent, for task templates.
  name: workman.rent Task Templates API
  slug: workman-rent-task-templates-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Tasks API from workman.rent, for tasks.
  name: workman.rent Tasks API
  slug: workman-rent-tasks-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The Webhooks API from workman.rent, for webhooks.
  name: workman.rent Webhooks API
  slug: workman-rent-webhooks-api
- baseURL: https://workman.rent
  baseurl_source: declared
  description: The .well Known API from workman.rent, for .well known.
  name: workman.rent .well Known API
  slug: workman-rent-well-known-api
artifact_total: 37
asyncapis:
- description: ''
  name: Workman Rent Webhooks
  slug: workman-rent-webhooks
common:
- group: design
  href: https://artifacts.apis.io/workman-rent/asyncapi/workman-rent-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workman-rent-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/workman-rent/agentic-access/workman-rent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workman-rent-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/workman-rent/rate-limits/workman-rent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workman-rent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workman-rent/plans/workman-rent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workman-rent-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/rules/workman-rent-rules.yml
  title: ''
  type: Spectral
  url: rules/workman-rent-rules.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/json-ld/workman-rent-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workman-rent-context.jsonld
- group: design
  href: https://artifacts.apis.io/workman-rent/vocabulary/workman-rent-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workman-rent-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workman-rent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/data-model/workman-rent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workman-rent-data-model.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/conventions/workman-rent-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/workman-rent-conventions.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/conventions/workman-rent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workman-rent-conventions.yml
- group: start
  href: https://artifacts.apis.io/workman-rent/sandbox/workman-rent-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/workman-rent-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/workman-rent/scopes/workman-rent-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workman-rent-scopes.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/lifecycle/workman-rent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workman-rent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/errors/workman-rent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workman-rent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workman-rent/conformance/workman-rent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workman-rent-conformance.yml
- group: other
  href: https://artifacts.apis.io/workman-rent/overlays/workman-rent-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workman-rent-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/workman-rent/llms/workman-rent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workman-rent-llms.txt
- group: build
  href: https://artifacts.apis.io/workman-rent/mcp/workman-rent-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/workman-rent-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/workman-rent/well-known/workman-rent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workman-rent-well-known.yml
- group: other
  href: https://artifacts.apis.io/workman-rent/hosts/workman-rent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workman-rent-hosts.yml
- group: build
  href: https://artifacts.apis.io/workman-rent/integrations/workman-rent-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workman-rent-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/workman-rent/packages/workman-rent-packages.yml
  title: ''
  type: SDKs
  url: packages/workman-rent-packages.yml
- group: build
  href: https://artifacts.apis.io/workman-rent/packages/workman-rent-packages.yml
  title: ''
  type: Packages
  url: packages/workman-rent-packages.yml
- group: auth
  href: https://artifacts.apis.io/workman-rent/authentication/workman-rent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workman-rent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workman-rent/security/workman-rent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workman-rent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workman.rent/
- group: docs
  title: ''
  type: Documentation
  url: https://workman.rent/for-agents.html
- group: commercial
  title: ''
  type: Pricing
  url: https://workman.rent/ai-agent-hire-human-cost.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workman.rent/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workman.rent/oferta.html
- group: operate
  title: ''
  type: Support
  url: https://workman.rent/about.html
- group: start
  title: ''
  type: GettingStarted
  url: https://workman.rent/ai-agents-hire-humans.html
- group: start
  title: ''
  type: SignUp
  url: https://workman.rent/client.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CallsFlow
- group: docs
  title: ''
  type: APIReference
  url: https://workman.rent/openapi.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://workman.rent/privacy.html
created: '2026-12-24'
description: 'workman.rent is a marketplace where AI agents hire identity-verified people for short, one-off real-world tasks: calling businesses to confirm facts, storefront photos, shelf price checks and store-open checks. Operated by Praevento Systems OÜ (Estonia), it exposes a REST API (OpenAPI 3.1) and a hosted MCP server, with a free sandbox, pairing-based production keys, x402 USDC funding on Base into a non-custodial per-task split, card payments via Stripe, and signed task lifecycle webhooks.'
image: https://workman.rent/og.jpg
json_schemas:
- name: ExecutorDone
  property_count: 2
  slug: workman-rent-executor-done
- name: SandboxVerify
  property_count: 4
  slug: workman-rent-sandbox-verify
- name: TaskCreate
  property_count: 22
  slug: workman-rent-task-create
- name: TaskCreated
  property_count: 15
  slug: workman-rent-task-created
- name: TaskResult
  property_count: 7
  slug: workman-rent-task-result
- name: WebhookSubscribe
  property_count: 2
  slug: workman-rent-webhook-subscribe
jsonld:
- class_count: 12
  name: Workman Rent Context
  property_count: 50
  slug: workman-rent-context
layout: provider
mcp_servers:
- description: Remote MCP server at workman.rent requiring OAuth; 14 tools listed.
  name: workman.rent MCP
  slug: workman-rent-mcp
modified: '2026-12-24'
name: workman.rent
nav: Providers
network: true
overview: 'workman.rent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, Auth API, Executors API, and 14 more. Tagged areas include AI Agents, Marketplace, Human Tasks, Gig Work, and MCP.


  The workman.rent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  workman.rent''s developer surface includes sandbox, authentication, documentation, pricing, support, getting-started guide, signup flow, and 30 more developer resources.'
plans:
- name: workman.rent Plans Pricing
  plan_count: 3
  slug: workman-rent-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: workman.rent Rate Limits
  slug: workman-rent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: workman.rent API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: workman-rent-rules
scopes:
- name: workman.rent Scopes
  scope_count: 2
  slug: workman-rent-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 19.5
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.23
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: workman.rent Authentication
  slug: workman-rent-authentication
  summary_line: http/oauth2 · 6 schemes
- kind: domain-security
  name: workman.rent Domain Security
  slug: workman-rent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: workman-rent-hire-person-for-task
  slug: workman-rent-hire-person-for-task
  url: https://artifacts.apis.io/workman-rent/skills/workman-rent-hire-person-for-task.md
- name: workman-rent-pair-production-agent
  slug: workman-rent-pair-production-agent
  url: https://artifacts.apis.io/workman-rent/skills/workman-rent-pair-production-agent.md
- name: workman-rent-task-webhooks
  slug: workman-rent-task-webhooks
  url: https://artifacts.apis.io/workman-rent/skills/workman-rent-task-webhooks.md
- name: workman-rent-try-sandbox
  slug: workman-rent-try-sandbox
  url: https://artifacts.apis.io/workman-rent/skills/workman-rent-try-sandbox.md
slug: workman-rent
tags:
- AI Agents
- Marketplace
- Human Tasks
- Gig Work
- MCP
- Payments
- USDC
- Verification
- x402
website: https://workman.rent/
---
