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
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 1
  name: Zoko Agentic Access
  operation_count: 63
  slug: zoko-agentic-access
  summary_line: 63 operations · 40 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources to get account level information
  name: Zoko Account API
  slug: zoko-account-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources to manage agents and teams
  name: Zoko Agent Management API
  slug: zoko-agent-management-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources for customer information
  name: Zoko Customer API
  slug: zoko-customer-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources for customer attributes
  name: Zoko Customer Attributes API
  slug: zoko-customer-attributes-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources to manage WhatsApp groups
  name: Zoko Group API
  slug: zoko-group-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources to manage messages
  name: Zoko Message API
  slug: zoko-message-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources to read customer segments
  name: Zoko Segment API
  slug: zoko-segment-api
- baseURL: https://chat.zoko.io/v2
  baseurl_source: declared
  description: Resources to manage webhooks
  name: Zoko Webhook API
  slug: zoko-webhook-api
artifact_total: 27
asyncapis:
- description: ''
  name: Zoko Webhooks
  slug: zoko-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/zoko/agentic-access/zoko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoko-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/zoko/rate-limits/zoko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoko-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoko/plans/zoko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoko-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoko/rules/zoko-rules.yml
  title: ''
  type: Spectral
  url: rules/zoko-rules.yml
- group: design
  href: https://artifacts.apis.io/zoko/json-ld/zoko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoko-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoko/vocabulary/zoko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoko/asyncapi/zoko-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zoko-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zoko/data-model/zoko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoko-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoko/conventions/zoko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoko-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zoko.io/legal
- group: auth
  href: https://artifacts.apis.io/zoko/security/zoko-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zoko-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zoko/authentication/zoko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoko-authentication.yml
- group: design
  href: https://artifacts.apis.io/zoko/lifecycle/zoko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoko/errors/zoko-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoko-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoko/errors/zoko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoko/conformance/zoko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoko-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoko/llms/zoko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoko-llms.txt
- group: other
  href: https://artifacts.apis.io/zoko/hosts/zoko-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zoko-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoko/integrations/zoko-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zoko-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoko/vendors/zoko-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zoko-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoko/packages/zoko-packages.yml
  title: ''
  type: SDKs
  url: packages/zoko-packages.yml
- group: build
  href: https://artifacts.apis.io/zoko/packages/zoko-packages.yml
  title: ''
  type: Packages
  url: packages/zoko-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.zoko.io/team/arjun-paul
- group: company
  title: ''
  type: Website
  url: https://www.zoko.io/
- group: auth
  href: https://artifacts.apis.io/zoko/security/zoko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoko-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zoko.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zoko.io/api-reference/zoko-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zoko.io/learning-topic/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.zoko.io/learning-centre/home
- group: company
  title: ''
  type: Blog
  url: https://www.zoko.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.zoko.io/learning-topic/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoko.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.live.zoko.io/login
- group: start
  title: ''
  type: SignUp
  url: https://apps.shopify.com/whatsapp-button-chat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoko.io/legal-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoko.io/legal-privacy-policy
- group: operate
  title: ''
  type: SLA
  url: https://www.zoko.io/legal-service-level-agreement
- group: other
  title: ''
  type: Subprocessors
  url: https://www.zoko.io/legal-sub-processors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zoko.io/legal-privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.zoko.io/legal-data-processing-addendum
created: '2026-12-24'
description: Zoko (the brand of Bourbon Science Inc., backed by Y Combinator) is a WhatsApp marketing and commerce platform for Shopify merchants, offering a shared team inbox, catalog syncing, broadcast campaigns, automation flows and AI agents. Its public REST API (v2, API-key authenticated) lets developers send WhatsApp messages and templates, manage customers, tags, custom attributes, segments, agents and WhatsApp groups, and receive message events through webhooks.
image: https://cdn.prod.website-files.com/62c7d8a855813a593f39ae0c/6afb8986d2e539edd9d57e6c_zoko-og-default.png
json_schemas:
- name: Attribute
  property_count: 12
  slug: zoko-attribute
- name: Customer
  property_count: 5
  slug: zoko-customer
- name: GroupDetailResponse
  property_count: 14
  slug: zoko-group-detail-response
- name: Message
  property_count: 14
  slug: zoko-message
- name: MessageTemplate
  property_count: 8
  slug: zoko-message-template
- name: SendMessage
  property_count: 11
  slug: zoko-send-message
jsonld:
- class_count: 82
  name: Zoko Context
  property_count: 152
  slug: zoko-context
layout: provider
modified: '2026-12-24'
name: Zoko
nav: Providers
network: true
overview: 'Zoko publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Agent Management API, Customer API, and 5 more. Tagged areas include WhatsApp, Messaging, Shopify Integration, E-commerce Automation, and Customer Service.


  The Zoko catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zoko''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, changelog, pricing, and 34 more developer resources.'
plans:
- name: Zoko Plans Pricing
  plan_count: 6
  slug: zoko-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Zoko Rate Limits
  slug: zoko-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Zoko API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 9
  slug: zoko-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 83.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zoko Authentication
  slug: zoko-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zoko Domain Security
  slug: zoko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zoko Trust Center
  slug: zoko-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: zoko-manage-customer
  slug: zoko-manage-customer
  url: https://artifacts.apis.io/zoko/skills/zoko-manage-customer.md
- name: zoko-manage-webhooks
  slug: zoko-manage-webhooks
  url: https://artifacts.apis.io/zoko/skills/zoko-manage-webhooks.md
- name: zoko-manage-whatsapp-group
  slug: zoko-manage-whatsapp-group
  url: https://artifacts.apis.io/zoko/skills/zoko-manage-whatsapp-group.md
- name: zoko-send-whatsapp-message
  slug: zoko-send-whatsapp-message
  url: https://artifacts.apis.io/zoko/skills/zoko-send-whatsapp-message.md
slug: zoko
tags:
- WhatsApp
- Messaging
- Shopify Integration
- E-commerce Automation
- Customer Service
- WhatsApp Marketing
- AI Chatbots
website: https://www.zoko.io/
---
