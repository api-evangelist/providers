---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: OXVO Agentic Access
  operation_count: 125
  slug: oxvo-com-agentic-access
  summary_line: 125 operations · 71 acting
api_count: 1
apis:
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Manage the teammates who handle conversations in OXVO.
  name: OXVO Agents API
  slug: oxvo-com-agents-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Control how conversations are assigned to agents or teams.
  name: OXVO Assignment API
  slug: oxvo-com-assignment-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Define rules that trigger actions when events occur and conditions match.
  name: OXVO Automation rules API
  slug: oxvo-com-automation-rules-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Install and manage bots within a workspace.
  name: OXVO Bot installations API
  slug: oxvo-com-bot-installations-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Create and manage contact records used to identify customers and attach context to conversations.
  name: OXVO Contacts API
  slug: oxvo-com-contacts-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Classify conversations for triage, automation, and reporting.
  name: OXVO Conversation labels API
  slug: oxvo-com-conversation-labels-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Create, list, and manage conversation threads across inboxes.
  name: OXVO Conversations API
  slug: oxvo-com-conversations-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Endpoints used by the CSAT survey flow.
  name: OXVO CSAT API
  slug: oxvo-com-csat-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Define custom fields for contacts and conversations.
  name: OXVO Custom attributes API
  slug: oxvo-com-custom-attributes-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Apply consistent labels to contacts for segmentation, routing rules, and reporting.
  name: OXVO Customer labels API
  slug: oxvo-com-customer-labels-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Manage help center content used for self-serve support.
  name: OXVO Help center API
  slug: oxvo-com-help-center-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Create and configure inboxes as operational entry points for customer conversations.
  name: OXVO Inboxes API
  slug: oxvo-com-inboxes-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Connect OXVO with external systems and manage integration settings.
  name: OXVO Integrations API
  slug: oxvo-com-integrations-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Manage the reusable labels available within a workspace.
  name: OXVO Labels API
  slug: oxvo-com-labels-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Create and reuse message templates to speed up replies and keep tone consistent.
  name: OXVO Macros API
  slug: oxvo-com-macros-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Send and manage messages inside conversations.
  name: OXVO Messages API
  slug: oxvo-com-messages-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Manage the authenticated user's profile and personal settings.
  name: OXVO Profile API
  slug: oxvo-com-profile-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Public chat endpoints for identifying and managing end-user contacts in embedded chat experiences.
  name: 'OXVO Public Chat: Contacts API'
  slug: oxvo-com-public-chat-contacts-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Public chat endpoints for creating, listing, and managing conversations from your product UI.
  name: 'OXVO Public Chat: Conversations API'
  slug: oxvo-com-public-chat-conversations-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Public chat endpoints for sending and retrieving messages inside embedded chat conversations.
  name: 'OXVO Public Chat: Messages API'
  slug: oxvo-com-public-chat-messages-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Access reporting and analytics endpoints for operational visibility.
  name: OXVO Reports API
  slug: oxvo-com-reports-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Manage saved filters used for queue views and operational reporting.
  name: OXVO Saved views API
  slug: oxvo-com-saved-views-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Group agents into teams for routing, workload distribution, and reporting.
  name: OXVO Teams API
  slug: oxvo-com-teams-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: Receive real-time event notifications from OXVO.
  name: OXVO Webhooks API
  slug: oxvo-com-webhooks-api
- baseURL: https://api.oxvo.com/
  baseurl_source: declared
  description: The Workspace settings API from OXVO — 1 operation(s) for workspace settings.
  name: OXVO Workspace settings API
  slug: oxvo-com-workspace-settings-api
artifact_total: 43
asyncapis:
- description: ''
  name: Oxvo Com Webhooks
  slug: oxvo-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/oxvo-com/capabilities/oxvo-com-capability-edges.yml
  title: OXVO Business Capability Map
  type: CapabilityMap
  url: capabilities/oxvo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oxvo-com/agentic-access/oxvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oxvo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oxvo-com/plans/oxvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oxvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oxvo-com/rules/oxvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oxvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/oxvo-com/json-ld/oxvo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oxvo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/oxvo-com/vocabulary/oxvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oxvo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oxvo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oxvo-com/asyncapi/oxvo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oxvo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oxvo-com/data-model/oxvo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oxvo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/oxvo-com/errors/oxvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oxvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oxvo-com/conformance/oxvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oxvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oxvo-com/llms/oxvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxvo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oxvo-com/hosts/oxvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oxvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oxvo-com/vendors/oxvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oxvo-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://oxvo.com/apps-store/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://oxvo.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://oxvo.statuspage.io/
- group: start
  title: ''
  type: Sandbox
  url: https://oxvo.com/console
- group: start
  title: ''
  type: Login
  url: https://oxvo.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://oxvo.com/changelog
- group: auth
  href: https://artifacts.apis.io/oxvo-com/authentication/oxvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oxvo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oxvo-com/security/oxvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oxvo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oxvo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oxvo.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://oxvo.com/builder
- group: operate
  title: ''
  type: Support
  url: https://oxvo.com/support
- group: company
  title: ''
  type: Blog
  url: https://oxvo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://oxvo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oxvo.com/company/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxvo.com/company/privacy-policy
created: '2026-11-20'
description: OXVO is an AI‑powered app builder and product analytics platform that enables teams to create, launch, and continuously improve web and mobile applications. It offers a unified dashboard for traffic, conversion, retention insights, and AI‑driven recommendations, along with tools like auto‑improve studio, co‑browsing, and omnichannel inboxes. OXVO aims to simplify the product lifecycle from development to growth, providing free and paid plans for individuals, startups, and enterprises.
image: https://framerusercontent.com/assets/DFSayq5xOKXWopr0w7jtopgbTz0.png
json_schemas:
- name: conversation_message_create_payload
  property_count: 7
  slug: oxvo-com-conversation-message-create-payload
- name: conversation
  property_count: 27
  slug: oxvo-com-conversation
- name: inbox_create_payload
  property_count: 16
  slug: oxvo-com-inbox-create-payload
- name: inbox
  property_count: 33
  slug: oxvo-com-inbox
- name: inbox_update_payload
  property_count: 16
  slug: oxvo-com-inbox-update-payload
- name: message
  property_count: 22
  slug: oxvo-com-message
jsonld:
- class_count: 92
  name: Oxvo Com Context
  property_count: 227
  slug: oxvo-com-context
layout: provider
modified: '2026-11-20'
name: OXVO
nav: Providers
network: true
overview: 'OXVO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agents API, Assignment API, Automation rules API, and 22 more. Tagged areas include Artificial Intelligence, App Builder, Analytics, Product, and Platform.


  The OXVO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OXVO''s developer surface includes sandbox, changelog, authentication, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
plans:
- name: OXVO Plans Pricing
  plan_count: 4
  slug: oxvo-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: OXVO API Rules
  rule_count: 68
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 9
  slug: oxvo-com-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.66
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OXVO Authentication
  slug: oxvo-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OXVO Domain Security
  slug: oxvo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: oxvo-com-add-agent-to-inbox
  slug: oxvo-com-add-agent-to-inbox
  url: https://artifacts.apis.io/oxvo-com/skills/oxvo-com-add-agent-to-inbox.md
- name: oxvo-com-create-and-retrieve-conversation
  slug: oxvo-com-create-and-retrieve-conversation
  url: https://artifacts.apis.io/oxvo-com/skills/oxvo-com-create-and-retrieve-conversation.md
- name: oxvo-com-create-retrieve-contact
  slug: oxvo-com-create-retrieve-contact
  url: https://artifacts.apis.io/oxvo-com/skills/oxvo-com-create-retrieve-contact.md
- name: oxvo-com-manage-messages
  slug: oxvo-com-manage-messages
  url: https://artifacts.apis.io/oxvo-com/skills/oxvo-com-manage-messages.md
- name: oxvo-com-manage-webhooks
  slug: oxvo-com-manage-webhooks
  url: https://artifacts.apis.io/oxvo-com/skills/oxvo-com-manage-webhooks.md
slug: oxvo-com
tags:
- Artificial Intelligence
- App Builder
- Analytics
- Product
- Platform
- Software-as-a-Service
website: https://oxvo.com/
---
