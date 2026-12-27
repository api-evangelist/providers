---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 8
  name: Ethora Agentic Access
  operation_count: 221
  slug: ethora-com-agentic-access
  summary_line: 221 operations · 148 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: 'AI Agents and their BotInstances. <br />ℹ️ An Agent is an account-level AI persona (prompt, model, Memory, knowledge, flows), embodied in an App as a BotInstance the first time it is invited into one '
  name: Ethora Agents API
  slug: ethora-com-agents-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: AI Widget integration endpoints. <br />ℹ️ The widget is the embeddable chat experience served by `assistant.js`; visitors are anonymous (XMPP-only Mongo Users tagged `isVisitor:true`), conversations a
  name: Ethora AI Widget API
  slug: ethora-com-ai-widget-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: Application and tenant-admin management. <br />ℹ️ Use `/v2/apps` and `/v2/apps/{appId}/...` for explicit backend/admin integrations.
  name: Ethora Apps API
  slug: ethora-com-apps-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: Authentication and session management.
  name: Ethora Auth API
  slug: ethora-com-auth-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: Chat endpoints (rooms, members, messages helpers) complementing the primary XMPP chat flow.
  name: Ethora Chats API
  slug: ethora-com-chats-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: Managing user uploaded files. ℹ️ Used for chat attachments, documents, user profiles, room media, digital collectibles, etc.
  name: Ethora Files API
  slug: ethora-com-files-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: The Push API from Ethora — 9 operation(s) for push.
  name: Ethora Push API
  slug: ethora-com-push-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: Secure sharing links for resources such as User Profiles and Documents. <br />ℹ️ Used when resource is not public and/or encrypted.
  name: Ethora Sharelinks API
  slug: ethora-com-sharelinks-api
- baseURL: https://api.chat.ethora.com
  baseurl_source: declared
  description: Managing Users. <br />ℹ️ Users are end user identities that have authenticated with one of the allowed sign on methods. <br />Each user receives an EVM (Ethereum) compatible "L2" cryptographic identit
  name: Ethora Users API
  slug: ethora-com-users-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/ethora-com/capabilities/ethora-com-capability-edges.yml
  title: Ethora Business Capability Map
  type: CapabilityMap
  url: capabilities/ethora-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ethora-com/agentic-access/ethora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ethora-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ethora-com/plans/ethora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ethora-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ethora-com/rules/ethora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ethora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ethora-com/json-ld/ethora-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ethora-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ethora-com/vocabulary/ethora-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ethora-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ethora-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ethora-com/data-model/ethora-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ethora-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ethora-com/authentication/ethora-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ethora-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ethora-com/errors/ethora-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ethora-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ethora-com/conformance/ethora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ethora-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ethora-com/llms/ethora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethora-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ethora-com/well-known/ethora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ethora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ethora-com/hosts/ethora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ethora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ethora-com/vendors/ethora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ethora-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ethora-com/packages/ethora-com-packages.yml
  title: ''
  type: Packages
  url: packages/ethora-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://ethora.com/glossary/webhook/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ethora.com/terms/
- group: build
  title: ''
  type: SDKs
  url: https://ethora.com/glossary/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ethora.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.chat.ethora.com/login/
- group: docs
  title: ''
  type: APIReference
  url: https://api.chat.ethora.com/api-docs/
- group: auth
  href: https://artifacts.apis.io/ethora-com/security/ethora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ethora.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ethora.com/ai-sdk/
- group: commercial
  title: ''
  type: Pricing
  url: https://ethora.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://ethora.com/blog/
created: '2026-11-07'
description: Ethora provides a unified Chat & AI SDK for web, iOS, and Android apps, enabling developers to build interactive messaging and AI agent experiences with low-code tools. The platform offers customizable components, secure room provisioning, and integration with VITALL's backend, supporting various plans from free to enterprise. Ethora's SDK simplifies adding chat, AI agents, and workflows to applications, targeting developers seeking rapid deployment and scalability.
image: https://ethora.com/wp-content/themes/ethora-theme/ethora-theme/images/og/home.png
json_schemas:
- name: AppTokenRotateResponse
  property_count: 7
  slug: ethora-com-app-token-rotate-response
- name: AuthTokens
  property_count: 2
  slug: ethora-com-auth-tokens
- name: ChatUserChatsResponse
  property_count: 6
  slug: ethora-com-chat-user-chats-response
- name: ChatUsersPatchBatchResponse
  property_count: 4
  slug: ethora-com-chat-users-patch-batch-response
- name: FileRecord
  property_count: 14
  slug: ethora-com-file-record
- name: LoginSuccessResponse
  property_count: 5
  slug: ethora-com-login-success-response
- name: MeResponse
  property_count: 6
  slug: ethora-com-me-response
- name: SharelinkCreateResponse
  property_count: 1
  slug: ethora-com-sharelink-create-response
- name: SharelinkListResponse
  property_count: 1
  slug: ethora-com-sharelink-list-response
- name: SignatureLogin
  property_count: 3
  slug: ethora-com-signature-login
- name: UserDataB2B
  property_count: 7
  slug: ethora-com-user-data-b2-b
- name: UserGoogleAppleFacebookLogin
  property_count: 4
  slug: ethora-com-user-google-apple-facebook-login
jsonld:
- class_count: 50
  name: Ethora Com Context
  property_count: 88
  slug: ethora-com-context
layout: provider
modified: '2026-11-07'
name: Ethora
nav: Providers
network: true
overview: 'Ethora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, AI Widget API, Apps API, and 6 more. Tagged areas include Chat, Artificial Intelligence, SDK, Low-Code, and Messaging.


  The Ethora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ethora''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Ethora Plans Pricing
  plan_count: 4
  slug: ethora-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Ethora API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 10
  slug: ethora-com-rules
score:
  band: developing
  composite: 48.5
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
    base: 48.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.53
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ethora Authentication
  slug: ethora-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ethora Domain Security
  slug: ethora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: ethora-com-auth-user-registration
  slug: ethora-com-auth-user-registration
  url: https://artifacts.apis.io/ethora-com/skills/ethora-com-auth-user-registration.md
- name: ethora-com-create-and-test-agent
  slug: ethora-com-create-and-test-agent
  url: https://artifacts.apis.io/ethora-com/skills/ethora-com-create-and-test-agent.md
- name: ethora-com-create-app-and-token
  slug: ethora-com-create-app-and-token
  url: https://artifacts.apis.io/ethora-com/skills/ethora-com-create-app-and-token.md
- name: ethora-com-manage-user-mfa
  slug: ethora-com-manage-user-mfa
  url: https://artifacts.apis.io/ethora-com/skills/ethora-com-manage-user-mfa.md
- name: ethora-com-sharelinks-manage
  slug: ethora-com-sharelinks-manage
  url: https://artifacts.apis.io/ethora-com/skills/ethora-com-sharelinks-manage.md
slug: ethora-com
tags:
- Chat
- Artificial Intelligence
- SDK
- Low-Code
- Messaging
website: https://ethora.com/
---
