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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MessageDesk provides a developer API documented at https://docs.messagedesk.com/. The docs describe endpoints for messaging, contacts, relays, and integrations, but no machine‑readable OpenAPI/GraphQL
  name: MessageDesk API
  slug: messagedesk-api-2
- description: MessageDesk API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: MessageDesk API
  slug: messagedesk-api
artifact_total: 14
asyncapis:
- description: ''
  name: Messagedesk Webhooks
  slug: messagedesk-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/messagedesk/plans/messagedesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/messagedesk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/messagedesk/rules/messagedesk-rules.yml
  title: ''
  type: Spectral
  url: rules/messagedesk-rules.yml
- group: design
  href: https://artifacts.apis.io/messagedesk/json-ld/messagedesk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/messagedesk-context.jsonld
- group: design
  href: https://artifacts.apis.io/messagedesk/vocabulary/messagedesk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/messagedesk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/messagedesk/asyncapi/messagedesk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/messagedesk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/messagedesk/data-model/messagedesk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/messagedesk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/messagedesk/authentication/messagedesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/messagedesk-authentication.yml
- group: design
  href: https://artifacts.apis.io/messagedesk/conformance/messagedesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/messagedesk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/messagedesk/llms/messagedesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/messagedesk-llms.txt
- group: other
  href: https://artifacts.apis.io/messagedesk/a2a/messagedesk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/messagedesk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/messagedesk/well-known/messagedesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/messagedesk-well-known.yml
- group: other
  href: https://artifacts.apis.io/messagedesk/hosts/messagedesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/messagedesk-hosts.yml
- group: other
  href: https://artifacts.apis.io/messagedesk/vendors/messagedesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/messagedesk-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.messagedesk.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.messagedesk.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.messagedesk.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.messagedesk.com
- group: operate
  title: ''
  type: Roadmap
  url: https://changelog.messagedesk.com/roadmap/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.messagedesk.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.messagedesk.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.messagedesk.com/media
- group: start
  title: ''
  type: Login
  url: https://www.messagedesk.com/log-in
- group: other
  title: ''
  type: Leadership
  url: https://www.messagedesk.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.messagedesk.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.messagedesk.com/relays/create-edit
- group: docs
  title: ''
  type: APIReference
  url: https://docs.messagedesk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/messagedesk
- group: auth
  href: https://artifacts.apis.io/messagedesk/security/messagedesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/messagedesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.messagedesk.com/
created: '2026-12-15'
description: MessageDesk provides a business texting inbox platform designed for operations teams to manage, route, and collaborate on SMS communications. The service offers features such as shared inboxes, team roles and permissions, contact and CRM sync, broadcast messaging, analytics, archiving, and compliance tools like SOC 2 and HIPAA. It integrates with over 9,000 tools and supports phone number provisioning, webhooks, and a robust API for developers to build custom workflows and automations.
image: https://cdn.prod.website-files.com/6349fd438ecb3a3594605225/63dd3a9bd4c06c39183e7b60_messagedesk-og-1200x630.webp
json_schemas:
- name: PostIntegrationsDeveloperZapierCreateCommentActionRequest
  property_count: 8
  slug: messagedesk-post-integrations-developer-zapier-create-comment-action-request
- name: PostIntegrationsDeveloperZapierCreateContactActionRequest
  property_count: 8
  slug: messagedesk-post-integrations-developer-zapier-create-contact-action-request
- name: PostIntegrationsDeveloperZapierSendBroadcastActionRequest
  property_count: 7
  slug: messagedesk-post-integrations-developer-zapier-send-broadcast-action-request
- name: PostIntegrationsDeveloperZapierSendGroupMessageActionRequest
  property_count: 7
  slug: messagedesk-post-integrations-developer-zapier-send-group-message-action-request
- name: PostIntegrationsDeveloperZapierSendMessageActionRequest
  property_count: 7
  slug: messagedesk-post-integrations-developer-zapier-send-message-action-request
- name: PostIntegrationsDeveloperZapierSubscribeResponse
  property_count: 9
  slug: messagedesk-post-integrations-developer-zapier-subscribe-response
jsonld:
- class_count: 29
  name: Messagedesk Context
  property_count: 25
  slug: messagedesk-context
layout: provider
modified: '2026-12-15'
name: MessageDesk
nav: Providers
network: true
overview: 'MessageDesk is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Texting, Dispatch, Compliance, Integration, and Messaging Inbox.


  The MessageDesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MessageDesk''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: MessageDesk Plans Pricing
  plan_count: 5
  slug: messagedesk-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MessageDesk API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: messagedesk-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 43.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 35.7
    developer_ergonomics: 37.2
    discoverability: 67.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MessageDesk Authentication
  slug: messagedesk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MessageDesk Domain Security
  slug: messagedesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: messagedesk
tags:
- Business Texting
- Dispatch
- Compliance
- Integration
- Messaging Inbox
website: https://www.messagedesk.com/
---
