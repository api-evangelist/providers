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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 45.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.arcdemo.io/api/v1
  baseurl_source: declared
  description: 'Run published ArcDemo demo agents from your own backend: start conversations, send messages (JSON or Server-Sent Events streaming), end conversations and read transcripts with summary and analysis. Au'
  name: ArcDemo Demo Agent API
  slug: demo-agent-api
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT and Cursor find, read, share, publish and draft edits to demos in an ArcDemo workspace, with OAut
  name: ArcDemo MCP Server
  slug: mcp-server
- description: Anonymous remote MCP server hosted with the ArcDemo documentation that lets AI assistants search the ArcDemo docs knowledge base, read documentation pages and submit documentation feedback.
  name: ArcDemo Docs MCP
  slug: docs-mcp
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/arcdemo-io/mcp/arcdemo-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/arcdemo-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/arcdemo-io/mcp/arcdemo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcdemo-io-mcp.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arcdemo.io/
- group: operate
  href: https://artifacts.apis.io/arcdemo-io/rate-limits/arcdemo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcdemo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcdemo-io/plans/arcdemo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcdemo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/rules/arcdemo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arcdemo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/json-ld/arcdemo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcdemo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcdemo-io/vocabulary/arcdemo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcdemo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arcdemo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/data-model/arcdemo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcdemo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/components/arcdemo-io-components.yml
  title: ''
  type: Components
  url: components/arcdemo-io-components.yml
- group: operate
  href: https://artifacts.apis.io/arcdemo-io/changelog/arcdemo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arcdemo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/conventions/arcdemo-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/arcdemo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/conventions/arcdemo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arcdemo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/arcdemo-io/authentication/arcdemo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcdemo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arcdemo-io/scopes/arcdemo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/arcdemo-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arcdemo.io/
- group: design
  href: https://artifacts.apis.io/arcdemo-io/lifecycle/arcdemo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arcdemo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/errors/arcdemo-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/arcdemo-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/arcdemo-io/conformance/arcdemo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcdemo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcdemo-io/llms/arcdemo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcdemo-io-llms.txt
- group: other
  href: https://artifacts.apis.io/arcdemo-io/a2a/arcdemo-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/arcdemo-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/arcdemo-io/well-known/arcdemo-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcdemo-io-security.txt
- group: auth
  href: https://artifacts.apis.io/arcdemo-io/well-known/arcdemo-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcdemo-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/arcdemo-io/well-known/arcdemo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcdemo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcdemo-io/hosts/arcdemo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arcdemo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/arcdemo-io/integrations/arcdemo-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/arcdemo-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arcdemo-io/vendors/arcdemo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arcdemo-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://arcdemo.io/legal/security
- group: auth
  href: https://artifacts.apis.io/arcdemo-io/security/arcdemo-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcdemo-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcdemo-io/security/arcdemo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcdemo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcdemo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcdemo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arcdemo.io/agent-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arcdemo.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://arcdemo.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://arcdemo.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://arcdemo.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcdemo.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcdemo.io/legal/terms
- group: start
  title: ''
  type: Login
  url: https://app.arcdemo.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.arcdemo.io/login?signup=1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arcdemo
- group: operate
  title: ''
  type: Support
  url: https://docs.arcdemo.io/help/troubleshooting
- group: other
  title: ''
  type: Subprocessors
  url: https://arcdemo.io/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://arcdemo.io/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://arcdemo.io/legal/security
- group: other
  title: ''
  type: DataResidency
  url: https://arcdemo.io/legal/security
created: '2026-12-24'
description: 'ArcDemo is an interactive product demo platform: teams capture a web app (Chrome extension) or native Mac app as screenshot, live-HTML, sandbox or video demos, add guided steps, AI voiceover and translations, then share them by link, embed, demo hub or custom domain and measure engagement with funnels, account analytics and CRM lead sync. Developers can run ArcDemo Demo Agents from their own backend through the Demo Agent REST API (Bearer API keys, signed Custom Channel webhooks) and connect AI assistants to a workspace through a remote OAuth 2.1 MCP server.'
image: https://arcdemo.io/og/arcdemo-product.png
json_schemas:
- name: GetAgentsAgentidConversationsConversationidResponse
  property_count: 6
  slug: arcdemo-io-get-agents-agentid-conversations-conversationid-response
- name: PostAgentsAgentidConversationsConversationidMessagesRequest
  property_count: 3
  slug: arcdemo-io-post-agents-agentid-conversations-conversationid-messages-request
- name: PostAgentsAgentidConversationsRequest
  property_count: 7
  slug: arcdemo-io-post-agents-agentid-conversations-request
- name: PostAgentsAgentidConversationsResponse
  property_count: 4
  slug: arcdemo-io-post-agents-agentid-conversations-response
- name: PostChannelsChannelidMessagesRequest
  property_count: 4
  slug: arcdemo-io-post-channels-channelid-messages-request
- name: PostChannelsChannelidMessagesResponse
  property_count: 6
  slug: arcdemo-io-post-channels-channelid-messages-response
jsonld:
- class_count: 8
  name: Arcdemo Io Context
  property_count: 24
  slug: arcdemo-io-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) connecting AI assistants such as Claude, ChatGPT and Cursor to an ArcDemo workspace: find and read demos, steps, share links, performance, drop-off, engage'
  name: ArcDemo MCP Server
  slug: arcdemo-mcp-server
modified: '2026-12-24'
name: ArcDemo
nav: Providers
network: true
overview: 'ArcDemo is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Demo Agent API, and 2 more. Tagged areas include Company, Interactive Demos, Product Demos, Sales Enablement, and Demo Automation.


  The ArcDemo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ArcDemo''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: ArcDemo Plans Pricing
  plan_count: 3
  slug: arcdemo-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: ArcDemo Rate Limits
  slug: arcdemo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ArcDemo API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: arcdemo-io-rules
scopes:
- name: ArcDemo Scopes
  scope_count: 22
  slug: arcdemo-io-scopes
  summary_line: 22 scopes
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.48
      facet: regulatory
      mean: 15.1
      score: 58.3
      weight: 0.15
    base: 53.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.12
  coverage:
    artifact_dirs: 27
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 57.6
    discoverability: 90.0
    operational_transparency: 71.4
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ArcDemo Authentication
  slug: arcdemo-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ArcDemo Domain Security
  slug: arcdemo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ArcDemo Vulnerability Disclosure
  slug: arcdemo-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: arcdemo-demo-agent-conversation
  slug: arcdemo-io-demo-agent-conversation
  url: https://artifacts.apis.io/arcdemo-io/skills/arcdemo-io-demo-agent-conversation.md
slug: arcdemo-io
tags:
- Company
- Interactive Demos
- Product Demos
- Sales Enablement
- Demo Automation
- AI Agents
- MCP
- Lead Capture
- Analytics
website: https://arcdemo.io/
---
