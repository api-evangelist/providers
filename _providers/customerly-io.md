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
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Customerly Agentic Access
  operation_count: 78
  slug: customerly-io-agentic-access
  summary_line: 78 operations · 40 acting
api_count: 2
apis:
- description: Customerly's remote Model Context Protocol server lets AI assistants such as Claude read and write Customerly contacts, companies, conversations, messages, documents, knowledge base articles, segments
  name: Customerly MCP Server
  slug: customerly-mcp-server
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Companies API from Customerly, for companies.
  name: Customerly Companies API
  slug: customerly-io-companies-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Contacts API from Customerly, for contacts.
  name: Customerly Contacts API
  slug: customerly-io-contacts-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Conversations API from Customerly, for conversations.
  name: Customerly Conversations API
  slug: customerly-io-conversations-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Documents API from Customerly, for documents.
  name: Customerly Documents API
  slug: customerly-io-documents-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Knowledge Base API from Customerly, for knowledge base.
  name: Customerly Knowledge Base API
  slug: customerly-io-knowledge-base-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Me API from Customerly, for me.
  name: Customerly Me API
  slug: customerly-io-me-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Messages API from Customerly, for messages.
  name: Customerly Messages API
  slug: customerly-io-messages-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Segments API from Customerly, for segments.
  name: Customerly Segments API
  slug: customerly-io-segments-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Tags API from Customerly, for tags.
  name: Customerly Tags API
  slug: customerly-io-tags-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Webhooks API from Customerly, for webhooks.
  name: Customerly Webhooks API
  slug: customerly-io-webhooks-api
- baseURL: https://api.customerly.io
  baseurl_source: declared
  description: The Whats App API from Customerly, for whats app.
  name: Customerly Whats App API
  slug: customerly-io-whats-app-api
artifact_total: 33
asyncapis:
- description: ''
  name: Customerly Io Webhooks
  slug: customerly-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/customerly-io/asyncapi/customerly-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/customerly-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/customerly-io/agentic-access/customerly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/customerly-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/customerly-io/plans/customerly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customerly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/rules/customerly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/customerly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/json-ld/customerly-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/customerly-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/customerly-io/vocabulary/customerly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/customerly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/customerly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/data-model/customerly-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/customerly-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/components/customerly-io-components.yml
  title: ''
  type: Components
  url: components/customerly-io-components.yml
- group: operate
  href: https://artifacts.apis.io/customerly-io/changelog/customerly-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/customerly-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/conventions/customerly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customerly-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/customerly-io/security/customerly-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/customerly-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/customerly-io/security/customerly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/customerly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/customerly-io/scopes/customerly-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/customerly-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.customerly.io/changelog/rest-api-v1-retirement-december-2026/
- group: design
  href: https://artifacts.apis.io/customerly-io/lifecycle/customerly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/customerly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/errors/customerly-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/customerly-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/errors/customerly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/customerly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/customerly-io/conformance/customerly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customerly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/customerly-io/llms/customerly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customerly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/customerly-io/mcp/customerly-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/customerly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/customerly-io/mcp/customerly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/customerly-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/customerly-io/well-known/customerly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customerly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/customerly-io/hosts/customerly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/customerly-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/customerly-io/vendors/customerly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/customerly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/customerly-io/packages/customerly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/customerly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/customerly-io/packages/customerly-io-packages.yml
  title: ''
  type: Packages
  url: packages/customerly-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://customerly.readme.io/reference/post_officialcustomerly_apipublic_v2_webhooks_webhooks_subscribe
- group: start
  title: ''
  type: DeveloperPortal
  url: https://customerly.readme.io/reference/intro-to-the-customerly-api
- group: auth
  href: https://artifacts.apis.io/customerly-io/authentication/customerly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customerly-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/customerly-io/security/customerly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customerly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://customerly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.customerly.io/
- group: docs
  title: ''
  type: APIReference
  url: https://customerly.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.customerly.io/en/articles/19273-getting-started-with-customerly-ai
- group: operate
  title: ''
  type: Support
  url: https://www.customerly.io/help-center/
- group: company
  title: ''
  type: Blog
  url: https://www.customerly.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.customerly.io/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Customerly
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.customerly.io/customerly#/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.customerly.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.customerly.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.customerly.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.customerly.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.customerly.io/privacy/
- group: auth
  title: ''
  type: Security
  url: https://www.customerly.io/security/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.customerly.io/subprocessors/
- group: other
  title: ''
  type: DataResidency
  url: https://www.customerly.io/security/
- group: other
  title: ''
  type: AITransparency
  url: https://www.customerly.io/eu-ai-act/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.customerly.io/security/
- group: build
  title: ''
  type: Integrations
  url: https://zapier.com/apps/customerly/integrations
created: '2026-12-24'
description: Customerly (Customerly Ltd, Dublin, Ireland) is an AI-first customer service platform for B2B and SaaS companies, combining an AI helpdesk, the Aura AI agent, AI live chat, a help center, surveys and marketing automation. Its REST API v2 lets developers manage contacts, companies, conversations and messages, documents, knowledge base articles, segments, tags, WhatsApp templates and webhooks with a Bearer access token, and a remote MCP server at mcp.customerly.io lets AI assistants such as Claude read and write workspace data through OAuth with per-resource permissions. Customer data is hosted in the EU.
image: https://www.customerly.io/images/og-image.jpg
json_schemas:
- name: ArticleModel
  property_count: 21
  slug: customerly-io-article-model
- name: ContactModel
  property_count: 69
  slug: customerly-io-contact-model
- name: ConversationModel
  property_count: 20
  slug: customerly-io-conversation-model
- name: DocumentFolderModel
  property_count: 10
  slug: customerly-io-document-folder-model
- name: DocumentModel
  property_count: 14
  slug: customerly-io-document-model
- name: MessageModel
  property_count: 16
  slug: customerly-io-message-model
jsonld:
- class_count: 79
  name: Customerly Io Context
  property_count: 229
  slug: customerly-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.customerly.io over streamable HTTP requiring OAuth.
  name: Customerly MCP server
  slug: customerly-mcp-server
modified: '2026-12-24'
name: Customerly
nav: Providers
network: true
overview: 'Customerly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Companies API, Contacts API, Conversations API, and 9 more. Tagged areas include Company, Customer Service, Help Desk, Live Chat, and AI Agents.


  The Customerly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Customerly''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 44 more developer resources.'
plans:
- name: Customerly Plans Pricing
  plan_count: 6
  slug: customerly-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Customerly Rate Limits
  slug: customerly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Customerly API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 6
  slug: customerly-io-rules
scopes:
- name: Customerly Scopes
  scope_count: 8
  slug: customerly-io-scopes
  summary_line: 8 scopes
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.28
      facet: regulatory
      mean: 15.1
      score: 57.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Customerly Authentication
  slug: customerly-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Customerly Domain Security
  slug: customerly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Customerly Vulnerability Disclosure
  slug: customerly-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Customerly Trust Center
  slug: customerly-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: customerly-io-handle-conversation
  slug: customerly-io-handle-conversation
  url: https://artifacts.apis.io/customerly-io/skills/customerly-io-handle-conversation.md
- name: customerly-io-subscribe-webhooks
  slug: customerly-io-subscribe-webhooks
  url: https://artifacts.apis.io/customerly-io/skills/customerly-io-subscribe-webhooks.md
- name: customerly-io-sync-contacts
  slug: customerly-io-sync-contacts
  url: https://artifacts.apis.io/customerly-io/skills/customerly-io-sync-contacts.md
slug: customerly-io
tags:
- Company
- Customer Service
- Help Desk
- Live Chat
- AI Agents
- Software-as-a-Service
- MCP
website: https://customerly.io/
---
