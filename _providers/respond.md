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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Respond.io Agentic Access
  operation_count: 20
  slug: respond-agentic-access
  summary_line: 20 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Internal collaboration comments on a contact.
  name: Respond.io Comments API
  slug: respond-comments-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Create, read, update, merge, list, and delete contacts.
  name: Respond.io Contacts API
  slug: respond-contacts-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Open, close, status, and assign conversations.
  name: Respond.io Conversations API
  slug: respond-conversations-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Structured contact metadata definitions.
  name: Respond.io Custom Fields API
  slug: respond-custom-fields-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Send messages to contacts and read message history.
  name: Respond.io Messages API
  slug: respond-messages-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Workspace tags and contact tag assignment.
  name: Respond.io Tags API
  slug: respond-tags-api
artifact_total: 35
asyncapis:
- description: ''
  name: Respond Webhooks
  slug: respond-webhooks
collections:
- collection_type: open
  name: Respond.io Developer Comments API
  slug: open-respond-comments-api
- collection_type: open
  name: Respond.io Developer Comments Contacts API
  slug: open-respond-contacts-api
- collection_type: open
  name: Respond.io Developer Comments Conversations API
  slug: open-respond-conversations-api
- collection_type: open
  name: Respond.io Developer Comments Custom Fields API
  slug: open-respond-custom-fields-api
- collection_type: open
  name: Respond.io Developer Comments Messages API
  slug: open-respond-messages-api
- collection_type: open
  name: Respond.io Developer Comments Tags API
  slug: open-respond-tags-api
- collection_type: open
  name: Respond.io Developer API
  slug: open-respond
common:
- group: design
  href: https://artifacts.apis.io/respond/conventions/respond-conventions.yml
  title: ''
  type: Conventions
  url: conventions/respond-conventions.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.respond.io/user/register
- group: agent
  href: https://artifacts.apis.io/respond/well-known/respond-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/respond-well-known.yml
- group: design
  href: https://artifacts.apis.io/respond/rules/respond-rules.yml
  title: ''
  type: Spectral
  url: rules/respond-rules.yml
- group: design
  href: https://artifacts.apis.io/respond/json-ld/respond-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/respond-context.jsonld
- group: design
  href: https://artifacts.apis.io/respond/vocabulary/respond-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/respond-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/respond/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/respond/asyncapi/respond-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/respond-webhooks.yml
- group: design
  href: https://artifacts.apis.io/respond/data-model/respond-data-model.yml
  title: ''
  type: DataModel
  url: data-model/respond-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.respond.io/
- group: design
  href: https://artifacts.apis.io/respond/errors/respond-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/respond-problem-types.yml
- group: design
  href: https://artifacts.apis.io/respond/conformance/respond-conformance.yml
  title: ''
  type: Conformance
  url: conformance/respond-conformance.yml
- group: agent
  href: https://artifacts.apis.io/respond/llms/respond-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/respond-llms.txt
- group: other
  href: https://artifacts.apis.io/respond/hosts/respond-hosts.yml
  title: ''
  type: Hosts
  url: hosts/respond-hosts.yml
- group: other
  href: https://artifacts.apis.io/respond/vendors/respond-vendors.yml
  title: ''
  type: Vendors
  url: vendors/respond-vendors.yml
- group: build
  href: https://artifacts.apis.io/respond/packages/respond-packages.yml
  title: ''
  type: SDKs
  url: packages/respond-packages.yml
- group: build
  href: https://artifacts.apis.io/respond/packages/respond-packages.yml
  title: ''
  type: Packages
  url: packages/respond-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://respond.io/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://respond.io/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://respond.io/help
- group: auth
  title: ''
  type: Security
  url: https://respond.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://respond.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://respond.io/press
- group: start
  title: ''
  type: GettingStarted
  url: https://respond.io/blog/whatsapp-crm
- group: commercial
  title: ''
  type: Pricing
  url: https://respond.io/pricing
- group: other
  href: https://artifacts.apis.io/respond/capabilities/respond-capability-edges.yml
  title: Respond.io Business Capability Map
  type: CapabilityMap
  url: capabilities/respond-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/respond/agentic-access/respond-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/respond-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/respond/security/respond-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/respond-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/respond/security/respond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respond-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/respond/authentication/respond-authentication.yml
  title: ''
  type: Authentication
  url: authentication/respond-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://respond.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.respond.io/
- group: commercial
  href: https://artifacts.apis.io/respond/plans/respond-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/respond-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/respond/rate-limits/respond-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/respond-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/respond/finops/respond-finops.yml
  title: ''
  type: FinOps
  url: finops/respond-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://respond.io/blog/rss.xml
coverage:
  checked: '2026-12-11'
  detail: API endpoints return 403 Unauthorized without authentication.
  evidence:
  - status: 403
    url: https://api.respond.io/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-20'
description: Respond.io is an AI-powered customer-conversation management platform that unifies omnichannel messaging - WhatsApp, Messenger, Instagram, Telegram, SMS, email, and website chat - into a single inbox. Its REST Developer API lets businesses manage contacts, send and read messages across channels, manage conversations, post comments, apply tags and custom fields, and subscribe to webhooks.
finops:
- has_sources: true
  method: derived
  name: Respond.io Finops
  primary_unit: subscription
  service_category: ''
  slug: respond-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/respond.png
json_schemas:
- name: Channel
  property_count: 4
  slug: respond-channel
- name: ContactCreate
  property_count: 8
  slug: respond-contact-create
- name: Contact
  property_count: 13
  slug: respond-contact
- name: Conversation
  property_count: 5
  slug: respond-conversation
- name: CustomField
  property_count: 4
  slug: respond-custom-field
- name: MessageResult
  property_count: 2
  slug: respond-message-result
- name: Message
  property_count: 7
  slug: respond-message
- name: MessageSend
  property_count: 2
  slug: respond-message-send
- name: Pagination
  property_count: 2
  slug: respond-pagination
- name: Tag
  property_count: 2
  slug: respond-tag
jsonld:
- class_count: 13
  name: Respond Context
  property_count: 33
  slug: respond-context
layout: provider
modified: '2026-06-20'
name: Respond.io
nav: Providers
network: true
overview: 'Respond.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Comments API, Contacts API, Conversations API, and 3 more. Tagged areas include Messaging, Omnichannel, Customer Conversations, WhatsApp, and Artificial Intelligence.


  The Respond.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Respond.io''s developer surface includes signup flow, support, getting-started guide, pricing, authentication, documentation, engineering blog, and 29 more developer resources.'
plans:
- name: Respond.io Plans Pricing
  plan_count: 4
  slug: respond-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Respond.io Rate Limits
  slug: respond-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Respond.io API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: respond-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.98
  coverage:
    artifact_dirs: 37
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 75.8
    developer_ergonomics: 56.4
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 64.9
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
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/respond/respond-2026-06-20T192954.png
security:
- kind: authentication
  name: Respond.io Authentication
  slug: respond-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Respond.io Domain Security
  slug: respond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Respond.io Trust Center
  slug: respond-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 2
skills:
- name: respond-contact-list-get
  slug: respond-contact-list-get
  url: https://artifacts.apis.io/respond/skills/respond-contact-list-get.md
- name: respond-send-and-get-message
  slug: respond-send-and-get-message
  url: https://artifacts.apis.io/respond/skills/respond-send-and-get-message.md
slug: respond
tags:
- Messaging
- Omnichannel
- Customer Conversations
- WhatsApp
- Artificial Intelligence
website: https://respond.io/
---
