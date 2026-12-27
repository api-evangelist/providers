---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.jetapi.io
  baseurl_source: declared
  description: REST API for sending WhatsApp, Telegram, SMS, VK/OK and MAX messages, bulk mailings and files with ordered cascade routing between channels, checking delivery status, looking up phone-number operators
  name: JetAPI Messaging API
  slug: jetapi-messaging-api
artifact_total: 12
asyncapis:
- description: ''
  name: Jetapi Io Webhooks
  slug: jetapi-io-webhooks
collections:
- collection_type: postman
  name: Jetapi
  slug: postman-jetapi-io-jetapi
common:
- group: commercial
  href: https://artifacts.apis.io/jetapi-io/plans/jetapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/rules/jetapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jetapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/vocabulary/jetapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jetapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jetapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/asyncapi/jetapi-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jetapi-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/jetapi-io/changelog/jetapi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jetapi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/conventions/jetapi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jetapi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/conventions/jetapi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jetapi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jetapi-io/authentication/jetapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jetapi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/errors/jetapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jetapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jetapi-io/conformance/jetapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jetapi-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/jetapi-io/mcp/jetapi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jetapi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jetapi-io/mcp/jetapi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jetapi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/jetapi-io/hosts/jetapi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jetapi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jetapi-io/integrations/jetapi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jetapi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jetapi-io/vendors/jetapi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jetapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/jetapi-io/packages/jetapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/jetapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/jetapi-io/packages/jetapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/jetapi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/jetapi-io/security/jetapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jetapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jetapi.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jetapi.io/
- group: start
  title: ''
  type: SignUp
  url: https://jetapi.io/login?subs_slug=jtp_individ&subs_type=temp
- group: start
  title: ''
  type: Login
  url: https://jetapi.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jetapi.io/privacypolicy
- group: company
  title: ''
  type: Blog
  url: https://jetapi.io/blog/whatsapp-marketing-tips
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jetapi
- group: build
  title: ''
  type: Postman
  url: https://docs.jetapi.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jetapi.io/privacypolicy
created: '2026-12-25'
description: JetAPI (JETAPI LLC) is a messaging API platform that connects WhatsApp, Telegram (personal accounts via TDLib and bots), SMS, VK/OK notifications and the MAX messenger to CRMs, booking systems and other business software. Its REST API sends single and bulk messages and files with cascade routing across channels, reports delivery status, manages webhooks for incoming messages and WhatsApp status events, embeds an iFrame web messenger, and lets corporate developers provision and manage messenger instances for their own customers. JetAPI also publishes an official MCP server for AI agents, an n8n community node and a WooCommerce plugin.
image: https://static.tildacdn.net/tild3362-6539-4264-b764-326664393838/Logo_JetApi.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 14 tools listed.
  name: JetAPI MCP Server
  slug: io-github-jetapi-jetapi-mcp-server
modified: '2026-12-25'
name: JetAPI
nav: Providers
network: true
overview: 'JetAPI is listed with 1 API on the [APIs.io](https://apis.io/) network: Messaging API. Tagged areas include Company, Messaging, WhatsApp, Telegram, and SMS.


  The JetAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  JetAPI''s developer surface includes changelog, authentication, documentation, API reference, signup flow, engineering blog, and 23 more developer resources.'
plans:
- name: JetAPI Plans Pricing
  plan_count: 2
  slug: jetapi-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: JetAPI Rate Limits
  slug: jetapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: JetAPI API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: jetapi-io-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 34.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 22.0
    developer_ergonomics: 43.6
    discoverability: 65.0
    operational_transparency: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: JetAPI Authentication
  slug: jetapi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: JetAPI Domain Security
  slug: jetapi-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: manage-webhooks
  slug: jetapi-io-manage-webhooks
  url: https://artifacts.apis.io/jetapi-io/skills/jetapi-io-manage-webhooks.md
- name: provision-customer-instance
  slug: jetapi-io-provision-customer-instance
  url: https://artifacts.apis.io/jetapi-io/skills/jetapi-io-provision-customer-instance.md
- name: send-message-and-track-delivery
  slug: jetapi-io-send-message-and-track-delivery
  url: https://artifacts.apis.io/jetapi-io/skills/jetapi-io-send-message-and-track-delivery.md
slug: jetapi-io
tags:
- Company
- Messaging
- WhatsApp
- Telegram
- SMS
- Chatbots
- Webhook
- MCP
- CRM Integration
website: https://jetapi.io/
---
