---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Zowie Agentic Access
  operation_count: 91
  slug: zowie-agentic-access
  summary_line: 91 operations · 51 acting
api_count: 4
apis:
- description: Remote MCP server documented by Zowie for connecting AI clients (Claude, ChatGPT/Codex, Gemini CLI, VS Code) to a Zowie workspace, with regional endpoints at eu1-mcp.api.getzowie.com/mcp and us1-mcp.a
  name: Zowie MCP Server
  slug: zowie-mcp-server
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The chatbot API from Zowie, for chatbot.
  name: Zowie Chatbot API
  slug: zowie-chatbot-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The config_mirror API from Zowie, for config_mirror.
  name: Zowie Config Mirror API
  slug: zowie-config-mirror-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The conversation_context API from Zowie, for conversation_context.
  name: Zowie Conversation Context API
  slug: zowie-conversation-context-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The crm API from Zowie, for crm.
  name: Zowie CRM API
  slug: zowie-crm-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The genai-search API from Zowie, for genai-search.
  name: Zowie Genai Search API
  slug: zowie-genai-search-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The import API from Zowie, for import.
  name: Zowie Import API
  slug: zowie-import-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The inbox API from Zowie, for inbox.
  name: Zowie Inbox API
  slug: zowie-inbox-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The interactions API from Zowie, for interactions.
  name: Zowie Interactions API
  slug: zowie-interactions-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The knowledge-base API from Zowie, for knowledge-base.
  name: Zowie Knowledge Base API
  slug: zowie-knowledge-base-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The outbound_calls API from Zowie, for outbound_calls.
  name: Zowie Outbound Calls API
  slug: zowie-outbound-calls-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The sales-skills API from Zowie, for sales-skills.
  name: Zowie Sales Skills API
  slug: zowie-sales-skills-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The saml API from Zowie, for saml.
  name: Zowie SAML API
  slug: zowie-saml-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The sms API from Zowie, for sms.
  name: Zowie Sms API
  slug: zowie-sms-api
- baseURL: https://waw.chat.getzowie.com
  baseurl_source: declared
  description: The Tr API from Zowie, for tr.
  name: Zowie Tr API
  slug: zowie-tr-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The user_management API from Zowie, for user_management.
  name: Zowie User Management API
  slug: zowie-user-management-api
- baseURL: https://eu1.api.getzowie.com/v1
  baseurl_source: declared
  description: The whatsapp API from Zowie, for whatsapp.
  name: Zowie WhatsApp API
  slug: zowie-whatsapp-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/zowie/agentic-access/zowie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zowie-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zowie/plans/zowie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zowie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zowie/rules/zowie-rules.yml
  title: ''
  type: Spectral
  url: rules/zowie-rules.yml
- group: design
  href: https://artifacts.apis.io/zowie/json-ld/zowie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zowie-context.jsonld
- group: design
  href: https://artifacts.apis.io/zowie/vocabulary/zowie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zowie-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zowie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zowie/data-model/zowie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zowie-data-model.yml
- group: design
  href: https://artifacts.apis.io/zowie/components/zowie-components.yml
  title: ''
  type: Components
  url: components/zowie-components.yml
- group: build
  href: https://artifacts.apis.io/zowie/cli/zowie-cli.yml
  title: ''
  type: CLI
  url: cli/zowie-cli.yml
- group: operate
  href: https://artifacts.apis.io/zowie/changelog/zowie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zowie-changelog.yml
- group: design
  href: https://artifacts.apis.io/zowie/conventions/zowie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zowie-conventions.yml
- group: start
  href: https://artifacts.apis.io/zowie/sandbox/zowie-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zowie-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getzowie.com/security
- group: auth
  href: https://artifacts.apis.io/zowie/security/zowie-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zowie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zowie/scopes/zowie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zowie-scopes.yml
- group: operate
  href: https://artifacts.apis.io/zowie/lifecycle/zowie-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zowie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zowie/lifecycle/zowie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zowie-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zowie/errors/zowie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zowie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zowie/conformance/zowie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zowie-conformance.yml
- group: other
  href: https://artifacts.apis.io/zowie/overlays/zowie-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zowie-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zowie/llms/zowie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zowie-llms.txt
- group: build
  href: https://artifacts.apis.io/zowie/mcp/zowie-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zowie-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zowie/mcp/zowie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zowie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zowie/well-known/zowie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zowie-well-known.yml
- group: other
  href: https://artifacts.apis.io/zowie/hosts/zowie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zowie-hosts.yml
- group: build
  href: https://artifacts.apis.io/zowie/integrations/zowie-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zowie-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zowie/vendors/zowie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zowie-vendors.yml
- group: build
  href: https://artifacts.apis.io/zowie/packages/zowie-packages.yml
  title: ''
  type: SDKs
  url: packages/zowie-packages.yml
- group: build
  href: https://artifacts.apis.io/zowie/packages/zowie-packages.yml
  title: ''
  type: Packages
  url: packages/zowie-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://getzowie.com/press
- group: start
  title: ''
  type: Login
  url: https://getzowie.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zowie.ai/docs
- group: auth
  href: https://artifacts.apis.io/zowie/authentication/zowie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zowie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zowie/security/zowie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zowie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zowie/security/zowie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zowie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zowie/security/zowie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zowie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getzowie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zowie.ai/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zowie.ai/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zowie.ai/docs/onboarding
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.zowie.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://getzowie.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://getzowie.com/updates
- group: operate
  title: ''
  type: StatusPage
  url: https://getzowie.com/platform-status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getzowie.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getzowie.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zowieai
- group: other
  title: ''
  type: Listing
  url: https://www.nasdaqprivatemarket.com/company/zowie/
created: '2026-12-01'
description: Zowie is an AI agent platform for enterprise customer service, delivering AI-powered automation that resolves, acts on and personalizes customer conversations across chat, email, voice and social channels in many languages. Its products include an AI agent with a decision engine and knowledge base, the Zowie Inbox for human agents, a Conversation SDK, ecommerce integrations, and the Zowie API and Ecommerce Tracking API documented at docs.zowie.ai. Zowie is privately held and is tracked on Nasdaq Private Market, whose listing links to getzowie.com.
image: https://getzowie.com/opengraph-image?e4828070ff1cdfdb
json_schemas:
- name: KnowledgeBasePolicy
  property_count: 8
  slug: zowie-knowledge-base-policy
- name: KnowledgeBasePolicyUpdate
  property_count: 4
  slug: zowie-knowledge-base-policy-update
- name: PermissionWithName
  property_count: 2
  slug: zowie-permission-with-name
- name: RealmView
  property_count: 8
  slug: zowie-realm-view
- name: SalesSkillsFileVersion
  property_count: 7
  slug: zowie-sales-skills-file-version
- name: SmsConfigUpdate
  property_count: 4
  slug: zowie-sms-config-update
jsonld:
- class_count: 120
  name: Zowie Context
  property_count: 239
  slug: zowie-context
layout: provider
mcp_servers:
- description: Zowie-hosted MCP server that lets an AI assistant investigate conversations, analyse failures and edit AI agent configuration (STAGING by default) in a Zowie account, acting as the signed-in user.
  name: Zowie MCP Server
  slug: zowie-mcp-server
modified: '2026-12-01'
name: Zowie
nav: Providers
network: true
overview: 'Zowie publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Chatbot API, Config Mirror API, Conversation Context API, and 14 more. Tagged areas include Company, Customer Service, Artificial Intelligence, AI Agents, and Chatbots.


  The Zowie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zowie''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Zowie Plans Pricing
  plan_count: 1
  slug: zowie-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Zowie Rate Limits
  slug: zowie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Zowie API Rules
  rule_count: 47
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 11
  slug: zowie-rules
scopes:
- name: Zowie Scopes
  scope_count: 6
  slug: zowie-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 17.9
      score: 43.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.8
  coverage:
    artifact_dirs: 32
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 76.2
    discoverability: 81.7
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
      marker_coverage: 6.3
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zowie Authentication
  slug: zowie-authentication
  summary_line: apiKey/oauth2/jwt · 4 schemes
- kind: domain-security
  name: Zowie Domain Security
  slug: zowie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zowie Vulnerability Disclosure
  slug: zowie-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Zowie Trust Center
  slug: zowie-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: zowie-handle-inbox-conversation
  slug: zowie-handle-inbox-conversation
  url: https://artifacts.apis.io/zowie/skills/zowie-handle-inbox-conversation.md
- name: zowie-manage-knowledge-base-articles
  slug: zowie-manage-knowledge-base-articles
  url: https://artifacts.apis.io/zowie/skills/zowie-manage-knowledge-base-articles.md
- name: zowie-stage-and-publish-agent-config
  slug: zowie-stage-and-publish-agent-config
  url: https://artifacts.apis.io/zowie/skills/zowie-stage-and-publish-agent-config.md
slug: zowie
tags:
- Company
- Customer Service
- Artificial Intelligence
- AI Agents
- Chatbots
- E-Commerce
website: https://getzowie.com/
---
