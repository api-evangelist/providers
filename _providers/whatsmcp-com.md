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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: WhatsMCP Agentic Access
  operation_count: 29
  slug: whatsmcp-com-agentic-access
  summary_line: 29 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.whatsmcp.com
  baseurl_source: declared
  description: The Accounts API from WhatsMCP — 3 operation(s) for accounts.
  name: WhatsMCP Accounts API
  slug: whatsmcp-com-accounts-api
- baseURL: https://api.whatsmcp.com
  baseurl_source: declared
  description: The Chats API from WhatsMCP — 6 operation(s) for chats.
  name: WhatsMCP Chats API
  slug: whatsmcp-com-chats-api
- baseURL: https://api.whatsmcp.com
  baseurl_source: declared
  description: The Contacts API from WhatsMCP — 4 operation(s) for contacts.
  name: WhatsMCP Contacts API
  slug: whatsmcp-com-contacts-api
- baseURL: https://api.whatsmcp.com
  baseurl_source: declared
  description: The Messages API from WhatsMCP — 6 operation(s) for messages.
  name: WhatsMCP Messages API
  slug: whatsmcp-com-messages-api
- baseURL: https://api.whatsmcp.com
  baseurl_source: declared
  description: The Templates API from WhatsMCP — 2 operation(s) for templates.
  name: WhatsMCP Templates API
  slug: whatsmcp-com-templates-api
- baseURL: https://api.whatsmcp.com
  baseurl_source: declared
  description: The Webhook API from WhatsMCP — 1 operation(s) for webhook.
  name: WhatsMCP Webhook API
  slug: whatsmcp-com-webhook-api
artifact_total: 22
asyncapis:
- description: ''
  name: Whatsmcp Com Webhooks
  slug: whatsmcp-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/whatsmcp-com/capabilities/whatsmcp-com-capability-edges.yml
  title: WhatsMCP Business Capability Map
  type: CapabilityMap
  url: capabilities/whatsmcp-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whatsmcp-com/agentic-access/whatsmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whatsmcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/whatsmcp-com/plans/whatsmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whatsmcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/rules/whatsmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whatsmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/json-ld/whatsmcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whatsmcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/vocabulary/whatsmcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whatsmcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whatsmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/asyncapi/whatsmcp-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whatsmcp-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/data-model/whatsmcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whatsmcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/whatsmcp-com/authentication/whatsmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whatsmcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/errors/whatsmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whatsmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whatsmcp-com/conformance/whatsmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whatsmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whatsmcp-com/llms/whatsmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatsmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whatsmcp-com/well-known/whatsmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whatsmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/whatsmcp-com/hosts/whatsmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatsmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatsmcp-com/vendors/whatsmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatsmcp-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://console.whatsmcp.com/webhooks
- group: operate
  title: ''
  type: Support
  url: https://console.whatsmcp.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://whatsmcp.com/plans
- group: start
  href: https://console.whatsmcp.com/register
  title: ''
  type: SignUp
  url: https://console.whatsmcp.com/register?utm_source=blog&utm_medium=article&utm_campaign=connect-whatsapp-to-pipedrive&utm_content=before-you-start
- group: start
  title: ''
  type: GettingStarted
  url: https://whatsmcp.com/blog/connect-whatsapp-to-pipedrive
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whatsmcp
- group: auth
  href: https://artifacts.apis.io/whatsmcp-com/security/whatsmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatsmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatsmcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whatsmcp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://whatsmcp.com/docs/rest
- group: company
  title: ''
  type: Blog
  url: https://whatsmcp.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatsmcp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatsmcp.com/terms
created: '2026-11-28'
description: WhatsMCP provides a no‑code platform that enables AI agents to send and receive WhatsApp messages, and offers an MCP server for LLMs like Claude, ChatGPT, and Cursor to interact via WhatsApp. It also supports voice SIP trunking for WhatsApp calls through PBX systems, a REST API with API‑key authentication, number‑check services, and business API integration with Meta Cloud. The service targets developers building AI‑driven communication tools and enterprises needing WhatsApp‑based customer engagement.
image: https://whatsmcp.com/og.jpg
json_schemas:
- name: GetChatOutput
  property_count: 5
  slug: whatsmcp-com-get-chat-output
- name: GetPlanOutput
  property_count: 20
  slug: whatsmcp-com-get-plan-output
- name: GetProfileOutput
  property_count: 11
  slug: whatsmcp-com-get-profile-output
- name: ListContactsOutput
  property_count: 7
  slug: whatsmcp-com-list-contacts-output
- name: ListMessagesOutput
  property_count: 6
  slug: whatsmcp-com-list-messages-output
- name: SendMessageBody
  property_count: 17
  slug: whatsmcp-com-send-message-body
jsonld:
- class_count: 54
  name: Whatsmcp Com Context
  property_count: 180
  slug: whatsmcp-com-context
layout: provider
modified: '2026-11-28'
name: WhatsMCP
nav: Providers
network: true
overview: 'WhatsMCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Chats API, Contacts API, and 3 more. Tagged areas include WhatsApp, AI Agents, SIP Trunking, Business-API, and Messaging Integration.


  The WhatsMCP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WhatsMCP''s developer surface includes authentication, support, pricing, signup flow, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: WhatsMCP Plans Pricing
  plan_count: 8
  slug: whatsmcp-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: WhatsMCP API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 1
  slug: whatsmcp-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.39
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
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WhatsMCP Authentication
  slug: whatsmcp-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: WhatsMCP Domain Security
  slug: whatsmcp-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: whatsmcp-com-list-and-read-chat-history
  slug: whatsmcp-com-list-and-read-chat-history
  url: https://artifacts.apis.io/whatsmcp-com/skills/whatsmcp-com-list-and-read-chat-history.md
- name: whatsmcp-com-manage-templates
  slug: whatsmcp-com-manage-templates
  url: https://artifacts.apis.io/whatsmcp-com/skills/whatsmcp-com-manage-templates.md
- name: whatsmcp-com-send-edit-delete-message
  slug: whatsmcp-com-send-edit-delete-message
  url: https://artifacts.apis.io/whatsmcp-com/skills/whatsmcp-com-send-edit-delete-message.md
slug: whatsmcp-com
tags:
- WhatsApp
- AI Agents
- SIP Trunking
- Business-API
- Messaging Integration
- Phone Systems
- Developer Tools
website: https://whatsmcp.com/
---
