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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: TalkJS Agentic Access
  operation_count: 52
  slug: talkjs-agentic-access
  summary_line: 52 operations · 33 acting
api_count: 2
apis:
- description: Core TalkJS REST API for chat functionality.
  name: TalkJS API
  slug: talkjs-api
- description: 'Server-to-server event delivery for message.sent, message.read, message.updated, message.deleted, user.created/updated, conversation.deleted, and notification lifecycle events, posted as JSON with an '
  name: TalkJS Webhooks API
  slug: talkjs-webhooks-api
- baseURL: https://api.talkjs.com/v1/{appId}
  baseurl_source: declared
  description: Create, update, list, and delete conversations.
  name: TalkJS Conversations API
  slug: talkjs-conversations-api
- baseURL: https://api.talkjs.com/v1/{appId}
  baseurl_source: declared
  description: Import messages with original timestamps.
  name: TalkJS Import API
  slug: talkjs-import-api
- baseURL: https://api.talkjs.com/v1/{appId}
  baseurl_source: declared
  description: Send, list, fetch, edit, delete messages, and manage reactions.
  name: TalkJS Messages API
  slug: talkjs-messages-api
- baseURL: https://api.talkjs.com/v1/{appId}
  baseurl_source: declared
  description: Add, update, and remove conversation participants.
  name: TalkJS Participants API
  slug: talkjs-participants-api
- baseURL: https://api.talkjs.com/v1/{appId}
  baseurl_source: declared
  description: Create, update, retrieve, and list users; manage presence.
  name: TalkJS Users API
  slug: talkjs-users-api
- baseURL: https://api.talkjs.com
  baseurl_source: declared
  description: Operations related to app metadata
  name: TalkJS App metadata API
  slug: talkjs-app-metadata-api
- baseURL: https://api.talkjs.com
  baseurl_source: declared
  description: Batch operations
  name: TalkJS Batch operations API
  slug: talkjs-batch-operations-api
- baseURL: https://api.talkjs.com
  baseurl_source: declared
  description: Operations related to files
  name: TalkJS Files API
  slug: talkjs-files-api
- baseURL: https://api.talkjs.com
  baseurl_source: declared
  description: Operations related to notifications
  name: TalkJS Notifications API
  slug: talkjs-notifications-api
- baseURL: https://api.talkjs.com
  baseurl_source: declared
  description: Operations related to participation
  name: TalkJS Participation API
  slug: talkjs-participation-api
- baseURL: https://api.talkjs.com
  baseurl_source: declared
  description: Operations related to user presence
  name: TalkJS User presence API
  slug: talkjs-user-presence-api
artifact_total: 45
asyncapis:
- description: ''
  name: Talkjs Webhooks
  slug: talkjs-webhooks
collections:
- collection_type: open
  name: TalkJS REST Conversations API
  slug: open-talkjs-conversations-api
- collection_type: open
  name: TalkJS REST Conversations Import API
  slug: open-talkjs-import-api
- collection_type: open
  name: TalkJS REST Conversations Messages API
  slug: open-talkjs-messages-api
- collection_type: open
  name: TalkJS REST Conversations Participants API
  slug: open-talkjs-participants-api
- collection_type: open
  name: TalkJS REST Conversations Users API
  slug: open-talkjs-users-api
- collection_type: open
  name: TalkJS REST API
  slug: open-talkjs
common:
- group: other
  href: https://artifacts.apis.io/talkjs/capabilities/talkjs-capability-edges.yml
  title: TalkJS Business Capability Map
  type: CapabilityMap
  url: capabilities/talkjs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/talkjs/llms/talkjs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talkjs-llms.txt
- group: design
  href: https://artifacts.apis.io/talkjs/rules/talkjs-rules.yml
  title: ''
  type: Spectral
  url: rules/talkjs-rules.yml
- group: design
  href: https://artifacts.apis.io/talkjs/json-ld/talkjs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/talkjs-context.jsonld
- group: design
  href: https://artifacts.apis.io/talkjs/vocabulary/talkjs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talkjs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/talkjs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/talkjs/asyncapi/talkjs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/talkjs-webhooks.yml
- group: design
  href: https://artifacts.apis.io/talkjs/data-model/talkjs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talkjs-data-model.yml
- group: build
  href: https://artifacts.apis.io/talkjs/cli/talkjs-cli.yml
  title: ''
  type: CLI
  url: cli/talkjs-cli.yml
- group: operate
  href: https://artifacts.apis.io/talkjs/changelog/talkjs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/talkjs-changelog.yml
- group: design
  href: https://artifacts.apis.io/talkjs/conventions/talkjs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talkjs-conventions.yml
- group: start
  href: https://artifacts.apis.io/talkjs/sandbox/talkjs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/talkjs-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://talkjs.com/security/
- group: design
  href: https://artifacts.apis.io/talkjs/errors/talkjs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talkjs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talkjs/conformance/talkjs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talkjs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/talkjs/well-known/talkjs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/talkjs-security.txt
- group: agent
  href: https://artifacts.apis.io/talkjs/well-known/talkjs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talkjs-well-known.yml
- group: other
  href: https://artifacts.apis.io/talkjs/hosts/talkjs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talkjs-hosts.yml
- group: build
  href: https://artifacts.apis.io/talkjs/integrations/talkjs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/talkjs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/talkjs/vendors/talkjs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talkjs-vendors.yml
- group: build
  href: https://artifacts.apis.io/talkjs/packages/talkjs-packages.yml
  title: ''
  type: SDKs
  url: packages/talkjs-packages.yml
- group: build
  href: https://artifacts.apis.io/talkjs/packages/talkjs-packages.yml
  title: ''
  type: Packages
  url: packages/talkjs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talkjs.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.talkjs.com/
- group: auth
  title: ''
  type: Security
  url: https://talkjs.com/security/
- group: start
  title: ''
  type: Sandbox
  url: https://talkjs.com/demo/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talkjs.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://talkjs.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://talkjs.com/dashboard/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://talkjs.com/docs/UI_Components/Changelog/?framework=javascript
- group: start
  title: ''
  type: GettingStarted
  url: https://talkjs.com/docs/REST_API
- group: agent
  href: https://artifacts.apis.io/talkjs/agentic-access/talkjs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talkjs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/talkjs/security/talkjs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/talkjs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/talkjs/security/talkjs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/talkjs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/talkjs/security/talkjs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkjs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/talkjs/authentication/talkjs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talkjs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/talkjs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/talkjs
- group: company
  title: ''
  type: Website
  url: https://talkjs.com
- group: docs
  title: ''
  type: Documentation
  url: https://talkjs.com/docs/
- group: commercial
  href: https://artifacts.apis.io/talkjs/plans/talkjs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talkjs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/talkjs/rate-limits/talkjs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talkjs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talkjs/finops/talkjs-finops.yml
  title: ''
  type: FinOps
  url: finops/talkjs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://talkjs.com/resources/rss/
- group: other
  href: https://artifacts.apis.io/talkjs/compliance/talkjs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/talkjs-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/talkjs/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://talkjs.com/.well-known/agent-skills/index.json
created: '2026-06-20'
description: TalkJS provides a scalable chat API and SDK that enables real‑time messaging, group chats, and rich UI components for web and mobile applications. Founded in 2016, it offers a customizable pre‑built chat UI, server‑side REST endpoints, webhook event delivery, and extensive documentation, serving developers worldwide across 90+ countries.
finops:
- has_sources: true
  method: generated
  name: TalkJS Finops
  primary_unit: ''
  service_category: Developer Tools and Communication
  slug: talkjs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talkjs.png
json_schemas:
- name: ConversationInput
  property_count: 5
  slug: talkjs-conversation-input
- name: ConversationList
  property_count: 1
  slug: talkjs-conversation-list
- name: Conversation
  property_count: 10
  slug: talkjs-conversation
- name: Custom
  property_count: 0
  slug: talkjs-custom
- name: ImportMessageInput
  property_count: 9
  slug: talkjs-import-message-input
- name: MessageList
  property_count: 1
  slug: talkjs-message-list
- name: Message
  property_count: 14
  slug: talkjs-message
- name: ParticipationInput
  property_count: 2
  slug: talkjs-participation-input
- name: Presence
  property_count: 3
  slug: talkjs-presence
- name: SendMessageInput
  property_count: 7
  slug: talkjs-send-message-input
- name: UserInput
  property_count: 10
  slug: talkjs-user-input
- name: UserList
  property_count: 1
  slug: talkjs-user-list
- name: User
  property_count: 12
  slug: talkjs-user
jsonld:
- class_count: 27
  name: Talkjs Context
  property_count: 57
  slug: talkjs-context
layout: provider
modified: '2026-06-20'
name: TalkJS
nav: Providers
network: true
overview: 'TalkJS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Conversations API, Import API, Messages API, and 10 more. Tagged areas include Chat, Messaging, Communications, SDK, and Webhook.


  The TalkJS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TalkJS''s developer surface includes CLI, changelog, sandbox, pricing, getting-started guide, authentication, documentation, and 40 more developer resources.'
plans:
- name: TalkJS Plans Pricing
  plan_count: 3
  slug: talkjs-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: TalkJS Rate Limits
  slug: talkjs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: TalkJS API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 6
  slug: talkjs-rules
score:
  band: exemplar
  composite: 74.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.76
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 35.6
    contract_quality: 77.4
    developer_ergonomics: 68.0
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 74.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 54.5
      total: 11
    mcp: unknown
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
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/talkjs/talkjs-2026-06-20T194905.png
security:
- kind: authentication
  name: TalkJS Authentication
  slug: talkjs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TalkJS Domain Security
  slug: talkjs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TalkJS Vulnerability Disclosure
  slug: talkjs-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: TalkJS Trust Center
  slug: talkjs-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 2
skills:
- name: talkjs-get-user-presence
  slug: talkjs-get-user-presence
  url: https://artifacts.apis.io/talkjs/skills/talkjs-get-user-presence.md
- name: talkjs-list-user-conversations-mark-read
  slug: talkjs-list-user-conversations-mark-read
  url: https://artifacts.apis.io/talkjs/skills/talkjs-list-user-conversations-mark-read.md
slug: talkjs
tags:
- Chat
- Messaging
- Communications
- SDK
- Webhook
website: https://talkjs.com
---
