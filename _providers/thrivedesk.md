---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: ThriveDesk Agentic Access
  operation_count: 90
  slug: thrivedesk-agentic-access
  summary_line: 90 operations · 58 acting
api_count: 1
apis:
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: File uploads and downloads on conversations.
  name: ThriveDesk Attachments API
  slug: thrivedesk-attachments-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Operating-hours profiles and the inbox channels they cover.
  name: ThriveDesk Business Hours API
  slug: thrivedesk-business-hours-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: People who send and receive messages.
  name: ThriveDesk Contacts API
  slug: thrivedesk-contacts-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Tickets and their thread events (replies, notes, drafts, scheduled replies, spam, snooze, merge, split, move, tags).
  name: ThriveDesk Conversations API
  slug: thrivedesk-conversations-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Dated closures that suspend business hours.
  name: ThriveDesk Holidays API
  slug: thrivedesk-holidays-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Mailboxes/channels and their automations, custom fields, and saved replies.
  name: ThriveDesk Inboxes API
  slug: thrivedesk-inboxes-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Public help centers, their articles, and member access.
  name: ThriveDesk Knowledge Base API
  slug: thrivedesk-knowledge-base-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: 'Thread events: message bodies and internal notes.'
  name: ThriveDesk Messages and Notes API
  slug: thrivedesk-messages-and-notes-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: 'Utilities: current user (`/v1/me`) and global search (`/v1/search`).'
  name: ThriveDesk Misc API
  slug: thrivedesk-misc-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Aggregate metrics for conversations, happiness, productivity, ratings, and agent performance.
  name: ThriveDesk Reports API
  slug: thrivedesk-reports-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Templated replies agents can apply to conversations.
  name: ThriveDesk Saved Replies API
  slug: thrivedesk-saved-replies-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Conversation labels, organized per organization.
  name: ThriveDesk Tags API
  slug: thrivedesk-tags-api
- baseURL: https://api.thrivedesk.com/v1
  baseurl_source: declared
  description: Teammates (agents, admins, owners) and their pending invitations.
  name: ThriveDesk Users API
  slug: thrivedesk-users-api
artifact_total: 30
asyncapis:
- description: ''
  name: Thrivedesk Webhooks
  slug: thrivedesk-webhooks
common:
- group: other
  href: https://artifacts.apis.io/thrivedesk/capabilities/thrivedesk-capability-edges.yml
  title: ThriveDesk Business Capability Map
  type: CapabilityMap
  url: capabilities/thrivedesk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thrivedesk/agentic-access/thrivedesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thrivedesk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/thrivedesk/plans/thrivedesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thrivedesk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thrivedesk/rules/thrivedesk-rules.yml
  title: ''
  type: Spectral
  url: rules/thrivedesk-rules.yml
- group: design
  href: https://artifacts.apis.io/thrivedesk/json-ld/thrivedesk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thrivedesk-context.jsonld
- group: design
  href: https://artifacts.apis.io/thrivedesk/vocabulary/thrivedesk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thrivedesk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thrivedesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thrivedesk/asyncapi/thrivedesk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thrivedesk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thrivedesk/data-model/thrivedesk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thrivedesk-data-model.yml
- group: design
  href: https://artifacts.apis.io/thrivedesk/errors/thrivedesk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thrivedesk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thrivedesk/conformance/thrivedesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thrivedesk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thrivedesk/llms/thrivedesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thrivedesk-llms.txt
- group: agent
  href: https://artifacts.apis.io/thrivedesk/well-known/thrivedesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thrivedesk-well-known.yml
- group: other
  href: https://artifacts.apis.io/thrivedesk/hosts/thrivedesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thrivedesk-hosts.yml
- group: other
  href: https://artifacts.apis.io/thrivedesk/vendors/thrivedesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thrivedesk-vendors.yml
- group: build
  href: https://artifacts.apis.io/thrivedesk/packages/thrivedesk-packages.yml
  title: ''
  type: SDKs
  url: packages/thrivedesk-packages.yml
- group: build
  href: https://artifacts.apis.io/thrivedesk/packages/thrivedesk-packages.yml
  title: ''
  type: Packages
  url: packages/thrivedesk-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.thrivedesk.com/en/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thrivedesk.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.thrivedesk.com/en
- group: auth
  title: ''
  type: Security
  url: https://www.thrivedesk.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thrivedesk.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.thrivedesk.com/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.thrivedesk.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.thrivedesk.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.thrivedesk.com/en/category/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.thrivedesk.com/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thrivedesk
- group: auth
  href: https://artifacts.apis.io/thrivedesk/authentication/thrivedesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thrivedesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thrivedesk/security/thrivedesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrivedesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thrivedesk.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.thrivedesk.com/en/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.thrivedesk.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thrivedesk.com/pricing/
created: '2026-11-16'
description: ThriveDesk provides an AI‑powered customer service and chatbot platform for e‑commerce businesses. It offers a unified inbox for email, chat, phone, SMS and WhatsApp, along with automation, analytics, and AI tools such as skills, guidance, training, escalation and memory. The platform includes a modern MCP server for AI assistants to search conversations and draft responses, and integrates with popular e‑commerce tools. Pricing plans cater to small teams and enterprises, and extensive documentation and support resources are available.
image: https://www.thrivedesk.com/og/index.jpg
json_schemas:
- name: CustomFieldCreate
  property_count: 9
  slug: thrivedesk-custom-field-create
- name: CustomFieldUpdate
  property_count: 6
  slug: thrivedesk-custom-field-update
- name: InboxConversationCreate
  property_count: 13
  slug: thrivedesk-inbox-conversation-create
- name: ReplyBody
  property_count: 6
  slug: thrivedesk-reply-body
- name: ScheduledReplyWrite
  property_count: 8
  slug: thrivedesk-scheduled-reply-write
- name: SplitBody
  property_count: 8
  slug: thrivedesk-split-body
jsonld:
- class_count: 109
  name: Thrivedesk Context
  property_count: 232
  slug: thrivedesk-context
layout: provider
modified: '2026-11-16'
name: ThriveDesk
nav: Providers
network: true
overview: 'ThriveDesk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Attachments API, Business Hours API, Contacts API, and 10 more. Tagged areas include Customer Service, Artificial Intelligence, Chatbots, E-Commerce, and Help Desk.


  The ThriveDesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ThriveDesk''s developer surface includes support, changelog, getting-started guide, API reference, authentication, documentation, engineering blog, and 27 more developer resources.'
plans:
- name: ThriveDesk Plans Pricing
  plan_count: 1
  slug: thrivedesk-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: ThriveDesk API Rules
  rule_count: 74
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 9
  slug: thrivedesk-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 17.9
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.18
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 64.5
    discoverability: 85.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: ThriveDesk Authentication
  slug: thrivedesk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ThriveDesk Domain Security
  slug: thrivedesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: thrivedesk-attachment-workflow
  slug: thrivedesk-attachment-workflow
  url: https://artifacts.apis.io/thrivedesk/skills/thrivedesk-attachment-workflow.md
- name: thrivedesk-create-tag
  slug: thrivedesk-create-tag
  url: https://artifacts.apis.io/thrivedesk/skills/thrivedesk-create-tag.md
- name: thrivedesk-inbox-start-conversation
  slug: thrivedesk-inbox-start-conversation
  url: https://artifacts.apis.io/thrivedesk/skills/thrivedesk-inbox-start-conversation.md
- name: thrivedesk-reply-with-draft
  slug: thrivedesk-reply-with-draft
  url: https://artifacts.apis.io/thrivedesk/skills/thrivedesk-reply-with-draft.md
slug: thrivedesk
tags:
- Customer Service
- Artificial Intelligence
- Chatbots
- E-Commerce
- Help Desk
website: https://www.thrivedesk.com
---
