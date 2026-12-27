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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Eloqra Agentic Access
  operation_count: 6
  slug: eloqra-app-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server over streamable HTTP for reading and answering chats, configuring the widget and writing the AI assistant's knowledge. Clients sign in with OAuth or send an Authorization Bearer head
  name: Eloqra MCP Server
  slug: eloqra-mcp-server
- baseURL: https://api.eloqra.app/v1
  baseurl_source: declared
  description: The Auth API from Eloqra, for auth.
  name: Eloqra Auth API
  slug: eloqra-app-auth-api
- baseURL: https://api.eloqra.app/v1
  baseurl_source: declared
  description: The Me API from Eloqra, for me.
  name: Eloqra Me API
  slug: eloqra-app-me-api
- baseURL: https://api.eloqra.app/v1
  baseurl_source: declared
  description: The Projects API from Eloqra, for projects.
  name: Eloqra Projects API
  slug: eloqra-app-projects-api
artifact_total: 18
asyncapis:
- description: ''
  name: Eloqra App Webhooks
  slug: eloqra-app-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/eloqra-app/agentic-access/eloqra-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eloqra-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/eloqra-app/rate-limits/eloqra-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eloqra-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eloqra-app/plans/eloqra-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eloqra-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/rules/eloqra-app-rules.yml
  title: ''
  type: Spectral
  url: rules/eloqra-app-rules.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/json-ld/eloqra-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eloqra-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/eloqra-app/vocabulary/eloqra-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eloqra-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eloqra-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/asyncapi/eloqra-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eloqra-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/data-model/eloqra-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eloqra-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/components/eloqra-app-components.yml
  title: ''
  type: Components
  url: components/eloqra-app-components.yml
- group: operate
  href: https://artifacts.apis.io/eloqra-app/changelog/eloqra-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eloqra-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/conventions/eloqra-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eloqra-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/lifecycle/eloqra-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eloqra-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/errors/eloqra-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/eloqra-app-error-codes.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/errors/eloqra-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eloqra-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eloqra-app/conformance/eloqra-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eloqra-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/eloqra-app/overlays/eloqra-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eloqra-app-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/eloqra-app/llms/eloqra-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eloqra-app-llms.txt
- group: build
  href: https://artifacts.apis.io/eloqra-app/mcp/eloqra-app-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/eloqra-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eloqra-app/mcp/eloqra-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eloqra-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eloqra-app/well-known/eloqra-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eloqra-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/eloqra-app/hosts/eloqra-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eloqra-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/eloqra-app/integrations/eloqra-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/eloqra-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eloqra-app/vendors/eloqra-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eloqra-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/eloqra-app/packages/eloqra-app-packages.yml
  title: ''
  type: Packages
  url: packages/eloqra-app-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://eloqra.app/glossary/webhook
- group: build
  title: ''
  type: SDKs
  url: https://eloqra.app/glossary/sdk
- group: auth
  href: https://artifacts.apis.io/eloqra-app/authentication/eloqra-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eloqra-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eloqra-app/security/eloqra-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eloqra-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eloqra.app
- group: docs
  title: ''
  type: Documentation
  url: https://eloqra.app/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://eloqra.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://eloqra.app/docs/getting-started
- group: docs
  title: MCP Server Documentation
  type: Documentation
  url: https://eloqra.app/docs/mcp
- group: company
  title: ''
  type: About
  url: https://eloqra.app/about
- group: company
  title: ''
  type: Blog
  url: https://eloqra.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://eloqra.app/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://eloqra.app/pricing
- group: build
  title: ''
  type: Integrations
  url: https://eloqra.app/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eloqra.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eloqra.app/privacy
created: '2026-12-24'
description: Eloqra is a live chat widget for websites, aimed at founders and small teams. Visitors' chats are answered by an AI assistant (on paid plans) that reads the owner's website, or by a person from the web inbox or from Telegram, including a Telegram Mini App. Developers and AI agents can use the public REST API at api.eloqra.app/v1 to create an account, create projects and fetch the widget's embed snippet, and a remote MCP server at api.eloqra.app/mcp exposes tools for listing and answering chats and configuring the widget.
image: https://eloqra.app/opengraph-image-35z9bs?4af2f34211405d4e
json_schemas:
- name: AgentInitExistingAccount
  property_count: 3
  slug: eloqra-app-agent-init-existing-account
- name: AgentInitNewAccount
  property_count: 4
  slug: eloqra-app-agent-init-new-account
- name: Project
  property_count: 1
  slug: eloqra-app-project
jsonld:
- class_count: 4
  name: Eloqra App Context
  property_count: 7
  slug: eloqra-app-context
layout: provider
mcp_servers:
- description: Remote MCP server run by Eloqra over streamable HTTP. The provider documents tools to list and create projects, fetch the widget install snippet, configure the widget, read and answer visitor conversa
  name: Eloqra MCP server
  slug: eloqra-mcp-server
modified: '2026-12-24'
name: Eloqra
nav: Providers
network: true
overview: 'Eloqra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Auth API, Me API, Projects API, and 1 more. Tagged areas include Company, Live Chat, Customer Service, Chat Widget, and Artificial Intelligence.


  The Eloqra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Eloqra''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Eloqra Plans Pricing
  plan_count: 3
  slug: eloqra-app-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Eloqra Rate Limits
  slug: eloqra-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Eloqra API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: eloqra-app-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.88
  coverage:
    artifact_dirs: 29
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 78.5
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 50.0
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
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eloqra Authentication
  slug: eloqra-app-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Eloqra Domain Security
  slug: eloqra-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: eloqra-install-widget
  slug: eloqra-app-install-widget
  url: https://artifacts.apis.io/eloqra-app/skills/eloqra-app-install-widget.md
- name: eloqra
  slug: eloqra-app-provider-eloqra-skill
  url: https://artifacts.apis.io/eloqra-app/skills/eloqra-app-provider-eloqra-skill.md
slug: eloqra-app
tags:
- Company
- Live Chat
- Customer Service
- Chat Widget
- Artificial Intelligence
- Telegram
- MCP
website: https://eloqra.app
---
