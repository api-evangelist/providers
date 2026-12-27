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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Supovia Agentic Access
  operation_count: 26
  slug: supovia-com-agentic-access
  summary_line: 26 operations · 13 acting
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP with OAuth) for operating Supovia support workspaces from Claude, ChatGPT, Cursor, Codex and other MCP clients, as listed in the provider's llms.txt.
  name: Supovia MCP Server
  slug: supovia-mcp-server
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Batch API from Supovia — 1 operation(s) for batch.
  name: Supovia Batch API
  slug: supovia-com-batch-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Conversations API from Supovia — 2 operation(s) for conversations.
  name: Supovia Conversations API
  slug: supovia-com-conversations-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Customers API from Supovia — 2 operation(s) for customers.
  name: Supovia Customers API
  slug: supovia-com-customers-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Documents API from Supovia — 2 operation(s) for documents.
  name: Supovia Documents API
  slug: supovia-com-documents-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Messages API from Supovia — 7 operation(s) for messages.
  name: Supovia Messages API
  slug: supovia-com-messages-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Sandbox API from Supovia — 3 operation(s) for sandbox.
  name: Supovia Sandbox API
  slug: supovia-com-sandbox-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Webhook subscriptions API from Supovia — 2 operation(s) for webhook subscriptions.
  name: Supovia Webhook subscriptions API
  slug: supovia-com-webhook-subscriptions-api
- baseURL: https://api.supovia.com
  baseurl_source: declared
  description: The Websites API from Supovia — 2 operation(s) for websites.
  name: Supovia Websites API
  slug: supovia-com-websites-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/supovia-com/agentic-access/supovia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/supovia-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/supovia-com/rate-limits/supovia-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supovia-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/supovia-com/plans/supovia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supovia-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/rules/supovia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/supovia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/json-ld/supovia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supovia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/supovia-com/vocabulary/supovia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supovia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/supovia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/data-model/supovia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supovia-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/components/supovia-com-components.yml
  title: ''
  type: Components
  url: components/supovia-com-components.yml
- group: build
  href: https://artifacts.apis.io/supovia-com/cli/supovia-com-cli.yml
  title: ''
  type: CLI
  url: cli/supovia-com-cli.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/conventions/supovia-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/supovia-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/conventions/supovia-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supovia-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/supovia-com/sandbox/supovia-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/supovia-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/supovia-com/scopes/supovia-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/supovia-com-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.supovia.com/api.md#compatibility-version
- group: design
  href: https://artifacts.apis.io/supovia-com/lifecycle/supovia-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supovia-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/errors/supovia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supovia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supovia-com/conformance/supovia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supovia-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/supovia-com/overlays/supovia-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/supovia-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/supovia-com/llms/supovia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supovia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/supovia-com/a2a/supovia-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/supovia-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/supovia-com/mcp/supovia-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/supovia-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/supovia-com/mcp/supovia-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supovia-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/supovia-com/well-known/supovia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supovia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supovia-com/hosts/supovia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supovia-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/supovia-com/integrations/supovia-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/supovia-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/supovia-com/vendors/supovia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supovia-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/supovia-com/packages/supovia-com-packages.yml
  title: ''
  type: SDKs
  url: packages/supovia-com-packages.yml
- group: build
  href: https://artifacts.apis.io/supovia-com/packages/supovia-com-packages.yml
  title: ''
  type: Packages
  url: packages/supovia-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/supovia-com/authentication/supovia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supovia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/supovia-com/security/supovia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supovia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.supovia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.supovia.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.supovia.com/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://www.supovia.com/api/
- group: company
  title: ''
  type: Blog
  url: https://www.supovia.com/blog/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supovia
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supovia.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.supovia.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.supovia.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supovia.com/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supovia.com/en/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.supovia.com/status
- group: design
  title: ''
  type: Webhooks
  url: https://www.supovia.com/integrations/webhooks/
- group: start
  title: ''
  type: Sandbox
  url: https://api.supovia.com/api/sandbox/documents
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.supovia.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supovia/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supovia/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supovia/claude-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://supovia.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://supovia.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.supovia.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.supovia.com/.well-known/skills/index.json
created: '2026-11-25'
description: Supovia (operated by Supovia LLC) is a customer-support platform that brings live chat, email and WhatsApp into one shared inbox, with an embeddable live-chat widget, an AI support agent that answers from your help center and hands off to your team, a help-center knowledge base, an AI phone receptionist and campaigns. For developers it publishes a REST API with HTTP Basic API-key auth and a keyless sandbox, webhooks, a CLI, an MCP server/connector for Claude and ChatGPT, and agent skills for operating support workspaces.
image: https://www.imagelato.com/images/favicon-supovia-b477d5ff-256w.png
json_schemas:
- name: DocumentPage
  property_count: 2
  slug: supovia-com-document-page
- name: Entity
  property_count: 3
  slug: supovia-com-entity
jsonld:
- class_count: 3
  name: Supovia Com Context
  property_count: 9
  slug: supovia-com-context
layout: provider
mcp_servers:
- description: 'Official remote Supovia MCP server (Streamable HTTP, OAuth) for operating a customer-support workspace: websites, conversations, help-center documents, campaigns, and approval-gated replies and resolu'
  name: Supovia MCP Server
  slug: supovia-mcp-server
modified: '2026-11-25'
name: Supovia
nav: Providers
network: true
overview: 'Supovia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Batch API, Conversations API, Customers API, and 6 more. Tagged areas include Company, Customer Service, Live Chat, Help Desk, and Shared Inbox.


  The Supovia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Supovia''s developer surface includes CLI, sandbox, authentication, documentation, API reference, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Supovia Plans Pricing
  plan_count: 1
  slug: supovia-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Supovia Rate Limits
  slug: supovia-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Supovia API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 5
  slug: supovia-com-rules
scopes:
- name: Supovia Scopes
  scope_count: 9
  slug: supovia-com-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.83
  coverage:
    artifact_dirs: 34
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 56.6
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Supovia Authentication
  slug: supovia-com-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Supovia Domain Security
  slug: supovia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: supovia
  slug: supovia
- name: support-operations
  slug: support-operations
- name: triage-inbox
  slug: triage-inbox
slug: supovia-com
tags:
- Company
- Customer Service
- Live Chat
- Help Desk
- Shared Inbox
- AI Agents
- WhatsApp
- Webhook
- MCP
website: https://www.supovia.com/
---
