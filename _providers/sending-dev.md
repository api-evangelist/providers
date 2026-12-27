---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 1
  name: Sending Agentic Access
  operation_count: 107
  slug: sending-dev-agentic-access
  summary_line: 107 operations · 61 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: The Attachments API from Sending — 3 operation(s) for attachments.
  name: Sending Attachments API
  slug: sending-dev-attachments-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Automations (journey DAG).
  name: Sending Automations API
  slug: sending-dev-automations-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Broadcast campaigns to lists and segments.
  name: Sending Campaigns API
  slug: sending-dev-campaigns-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: The Commerce API from Sending — 4 operation(s) for commerce.
  name: Sending Commerce API
  slug: sending-dev-commerce-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Contacts and per-channel identities.
  name: Sending Contacts API
  slug: sending-dev-contacts-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Custom contact fields.
  name: Sending Custom Fields API
  slug: sending-dev-custom-fields-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Sending domain onboarding and verification.
  name: Sending Domains API
  slug: sending-dev-domains-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Allow/block rules for inbound mail.
  name: Sending Email Rules API
  slug: sending-dev-email-rules-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Transactional email sending.
  name: Sending Emails API
  slug: sending-dev-emails-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Behavioral event ingestion.
  name: Sending Events API
  slug: sending-dev-events-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: The Images API from Sending — 1 operation(s) for images.
  name: Sending Images API
  slug: sending-dev-images-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Data import and migration (ActiveCampaign).
  name: Sending Imports API
  slug: sending-dev-imports-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Email inboxes for AI agents.
  name: Sending Inboxes API
  slug: sending-dev-inboxes-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: External connectors (PostHog, ...).
  name: Sending Integrations API
  slug: sending-dev-integrations-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Static contact lists.
  name: Sending Lists API
  slug: sending-dev-lists-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Multi-channel transactional sending (email, WhatsApp, Telegram).
  name: Sending Messages API
  slug: sending-dev-messages-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Dynamic segments (rule tree).
  name: Sending Segments API
  slug: sending-dev-segments-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Contact tags.
  name: Sending Tags API
  slug: sending-dev-tags-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: The Templates API from Sending — 2 operation(s) for templates.
  name: Sending Templates API
  slug: sending-dev-templates-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Usage snapshot against the plan.
  name: Sending Usage API
  slug: sending-dev-usage-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: UTM touches, conversions and attribution.
  name: Sending UTM API
  slug: sending-dev-utm-api
- baseURL: https://sending.dev/api/v1
  baseurl_source: declared
  description: Signed webhooks for email events.
  name: Sending Webhooks API
  slug: sending-dev-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Sending Dev Webhooks
  slug: sending-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sending-dev/capabilities/sending-dev-capability-edges.yml
  title: Sending Business Capability Map
  type: CapabilityMap
  url: capabilities/sending-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sending-dev/agentic-access/sending-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sending-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sending-dev/rate-limits/sending-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sending-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sending-dev/plans/sending-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sending-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/rules/sending-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sending-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/json-ld/sending-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sending-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sending-dev/vocabulary/sending-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sending-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/asyncapi/sending-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sending-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/data-model/sending-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sending-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/conventions/sending-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sending-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/conventions/sending-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sending-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sending-dev/authentication/sending-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sending-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/errors/sending-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sending-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sending-dev/conformance/sending-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sending-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sending-dev/llms/sending-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sending-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/sending-dev/well-known/sending-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sending-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sending-dev/hosts/sending-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sending-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sending-dev/vendors/sending-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sending-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/sending-dev/packages/sending-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/sending-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/sending-dev/packages/sending-dev-packages.yml
  title: ''
  type: Packages
  url: packages/sending-dev-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sending.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sending.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://sending.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://sending.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sending.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://sending.dev/api-reference
- group: auth
  href: https://artifacts.apis.io/sending-dev/security/sending-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sending-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sending.dev/
created: '2026-11-24'
description: Sending provides email, WhatsApp, and Telegram messaging via its Model Context Protocol (MCP) and a REST API. The platform enables AI agents to build and ship automations with server‑side guardrails, offering a free tier without requiring a credit card. It targets developers needing transactional email and multi‑channel communication, emphasizing privacy, compliance, and easy integration.
image: https://sending.dev/opengraph-image?6954d1658f1d2c91
json_schemas:
- name: AutomationStats
  property_count: 13
  slug: sending-dev-automation-stats
- name: CreateSegment
  property_count: 2
  slug: sending-dev-create-segment
- name: Journey
  property_count: 4
  slug: sending-dev-journey
- name: PatchSegment
  property_count: 2
  slug: sending-dev-patch-segment
- name: SegmentPreviewBody
  property_count: 1
  slug: sending-dev-segment-preview-body
- name: SendMessageInput
  property_count: 0
  slug: sending-dev-send-message-input
jsonld:
- class_count: 120
  name: Sending Dev Context
  property_count: 254
  slug: sending-dev-context
layout: provider
modified: '2026-11-24'
name: Sending
nav: Providers
network: true
overview: 'Sending publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Attachments API, Automations API, Campaigns API, and 19 more. Tagged areas include Email, Messaging, AI Agents, and Automation.


  The Sending catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sending''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: Sending Plans Pricing
  plan_count: 9
  slug: sending-dev-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Sending Rate Limits
  slug: sending-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Sending API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 6
  slug: sending-dev-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Sending Authentication
  slug: sending-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sending Domain Security
  slug: sending-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sending-dev
tags:
- Email
- Messaging
- AI Agents
- Automation
website: https://sending.dev/
---
