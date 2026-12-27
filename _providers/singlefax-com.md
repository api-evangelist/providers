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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: full
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 83.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: SingleFax Agentic Access
  operation_count: 36
  slug: singlefax-com-agentic-access
  summary_line: 36 operations · 19 acting
api_count: 1
apis:
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Product SKUs and HITL checkout
  name: SingleFax Catalog API
  slug: singlefax-com-catalog-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: UCP / ACP credit packs with hosted buyer approval
  name: SingleFax Commerce API
  slug: singlefax-com-commerce-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Prepaid credit balance
  name: SingleFax Credits API
  slug: singlefax-com-credits-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Send and poll faxes
  name: SingleFax Faxes API
  slug: singlefax-com-faxes-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Received faxes (inbox:read)
  name: SingleFax Inbox API
  slug: singlefax-com-inbox-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Autonomous MPP (HTTP 402)
  name: SingleFax Machine API
  slug: singlefax-com-machine-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Fax numbers
  name: SingleFax Numbers API
  slug: singlefax-com-numbers-api
- baseURL: https://singlefax.com
  baseurl_source: declared
  description: Document upload capabilities
  name: SingleFax Uploads API
  slug: singlefax-com-uploads-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/singlefax-com/agentic-access/singlefax-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/singlefax-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/singlefax-com/plans/singlefax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/singlefax-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/rules/singlefax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/singlefax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/json-ld/singlefax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/singlefax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/singlefax-com/vocabulary/singlefax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/singlefax-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/singlefax-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/data-model/singlefax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/singlefax-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/singlefax-com/cli/singlefax-com-cli.yml
  title: ''
  type: CLI
  url: cli/singlefax-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/singlefax-com/changelog/singlefax-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/singlefax-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/conventions/singlefax-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/singlefax-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/conventions/singlefax-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/singlefax-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/singlefax-com/sandbox/singlefax-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/singlefax-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/singlefax-com/security/singlefax-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/singlefax-com-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/singlefax-com/lifecycle/singlefax-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/singlefax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/lifecycle/singlefax-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/singlefax-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/errors/singlefax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/singlefax-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/singlefax-com/conformance/singlefax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/singlefax-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/singlefax-com/overlays/singlefax-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/singlefax-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/singlefax-com/llms/singlefax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/singlefax-com-llms.txt
- group: other
  href: https://artifacts.apis.io/singlefax-com/a2a/singlefax-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/singlefax-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/singlefax-com/mcp/singlefax-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/singlefax-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/singlefax-com/mcp/singlefax-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/singlefax-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/singlefax-com/well-known/singlefax-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/singlefax-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/singlefax-com/well-known/singlefax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/singlefax-com-security.txt
- group: auth
  href: https://artifacts.apis.io/singlefax-com/well-known/singlefax-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/singlefax-com-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/singlefax-com/well-known/singlefax-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/singlefax-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/singlefax-com/well-known/singlefax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/singlefax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/singlefax-com/hosts/singlefax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/singlefax-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/singlefax-com/integrations/singlefax-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/singlefax-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/singlefax-com/vendors/singlefax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/singlefax-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/singlefax-com/packages/singlefax-com-packages.yml
  title: ''
  type: SDKs
  url: packages/singlefax-com-packages.yml
- group: build
  href: https://artifacts.apis.io/singlefax-com/packages/singlefax-com-packages.yml
  title: ''
  type: Packages
  url: packages/singlefax-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://singlefax.com/login?redirect=/dashboard/webhooks
- group: auth
  href: https://artifacts.apis.io/singlefax-com/scopes/singlefax-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/singlefax-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/singlefax-com/authentication/singlefax-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/singlefax-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/singlefax-com/security/singlefax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/singlefax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/singlefax-com/security/singlefax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singlefax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://singlefax.com/
- group: docs
  title: ''
  type: Documentation
  url: https://singlefax.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://singlefax.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://singlefax.com/openapi
- group: auth
  title: ''
  type: Authentication
  url: https://singlefax.com/auth
- group: design
  title: ''
  type: Versioning
  url: https://singlefax.com/versioning
- group: company
  title: ''
  type: Blog
  url: https://singlefax.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://singlefax.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://singlefax.com/support
- group: operate
  title: ''
  type: Contact
  url: https://singlefax.com/contact
- group: company
  title: ''
  type: About
  url: https://singlefax.com/about
- group: start
  title: ''
  type: Login
  url: https://singlefax.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://singlefax.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://singlefax.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.singlefax.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SingleFax
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/singlefax/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://singlefax.com/llms.txt
- group: other
  title: ''
  type: AIAgents
  url: https://singlefax.com/agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/singlefax/singlefax-cursor
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://singlefax.com/.well-known/agent-skills/index.json
created: '2026-11-25'
description: SingleFax is a pay-per-fax service operated by Monocube LLC (Sheridan, Wyoming) for sending and receiving faxes from a browser, email, mobile apps, a backend, or an AI agent without a monthly plan. Domestic sends start at $0.99 for up to 10 pages, with 30-day, lifetime and company fax numbers available. Developers use a REST API documented with an OpenAPI 3.0 specification and API-key authentication with prepaid credits, the @singlefax/cli npm package, a remote MCP server at https://singlefax.com/mcp for chat-based agents, and machine payments via Stripe Shared Payment Tokens (HTTP 402).
image: https://avatars.githubusercontent.com/u/324097856?v=4
json_schemas:
- name: FaxOrderDetail
  property_count: 20
  slug: singlefax-com-fax-order-detail
- name: FaxOrder
  property_count: 14
  slug: singlefax-com-fax-order
- name: InboundNumberList
  property_count: 2
  slug: singlefax-com-inbound-number-list
- name: ReceivedFaxDetail
  property_count: 12
  slug: singlefax-com-received-fax-detail
- name: SendFaxRequest
  property_count: 5
  slug: singlefax-com-send-fax-request
- name: SkuList
  property_count: 1
  slug: singlefax-com-sku-list
jsonld:
- class_count: 20
  name: Singlefax Com Context
  property_count: 76
  slug: singlefax-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server operated by SingleFax (Monocube LLC) for sending faxes from Claude, ChatGPT, Cursor, Codex and VS Code. Streamable HTTP with OAuth 2.1. Server name com.singlefax/fax, versio
  name: SingleFax MCP Server
  slug: com-singlefax-fax
modified: '2026-11-25'
name: SingleFax
nav: Providers
network: true
overview: 'SingleFax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalog API, Commerce API, Credits API, and 5 more. Tagged areas include Company, Fax, Online Fax, Communications, and Documents.


  The SingleFax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SingleFax''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, engineering blog, and 51 more developer resources.'
plans:
- name: SingleFax Plans Pricing
  plan_count: 8
  slug: singlefax-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: SingleFax Rate Limits
  slug: singlefax-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SingleFax API Rules
  rule_count: 65
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 9
  slug: singlefax-com-rules
scopes:
- name: SingleFax Scopes
  scope_count: 10
  slug: singlefax-com-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 19.5
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.79
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.3
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.8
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SingleFax Authentication
  slug: singlefax-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: SingleFax Domain Security
  slug: singlefax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SingleFax Vulnerability Disclosure
  slug: singlefax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: singlefax-buy-credits-and-numbers
  slug: singlefax-com-buy-credits
  url: https://artifacts.apis.io/singlefax-com/skills/singlefax-com-buy-credits.md
- name: singlefax-check-fax-status
  slug: singlefax-com-check-fax-status
  url: https://artifacts.apis.io/singlefax-com/skills/singlefax-com-check-fax-status.md
- name: singlefax-machine-fax-mpp
  slug: singlefax-com-machine-fax-mpp
  url: https://artifacts.apis.io/singlefax-com/skills/singlefax-com-machine-fax-mpp.md
- name: singlefax-send-a-fax
  slug: singlefax-com-send-a-fax
  url: https://artifacts.apis.io/singlefax-com/skills/singlefax-com-send-a-fax.md
slug: singlefax-com
tags:
- Company
- Fax
- Online Fax
- Communications
- Documents
- Payments
- MCP
- AI Agents
website: https://singlefax.com/
---
