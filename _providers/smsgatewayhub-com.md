---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for SMS, OTP, WhatsApp, RCS, Voice and Email services.
  name: SMSGatewayHub API
  slug: smsgatewayhub-api
- baseURL: https://www.smsgatewayhub.com
  baseurl_source: declared
  description: SMSGatewayHub API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: SMSGatewayHub API
  slug: smsgatewayhub-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Smsgatewayhub Com Webhooks
  slug: smsgatewayhub-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/smsgatewayhub-com/plans/smsgatewayhub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smsgatewayhub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smsgatewayhub-com/rules/smsgatewayhub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smsgatewayhub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smsgatewayhub-com/json-ld/smsgatewayhub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smsgatewayhub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/smsgatewayhub-com/vocabulary/smsgatewayhub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smsgatewayhub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smsgatewayhub-com/asyncapi/smsgatewayhub-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/smsgatewayhub-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/smsgatewayhub-com/data-model/smsgatewayhub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smsgatewayhub-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/smsgatewayhub-com/conformance/smsgatewayhub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smsgatewayhub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smsgatewayhub-com/llms/smsgatewayhub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smsgatewayhub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/smsgatewayhub-com/mcp/smsgatewayhub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smsgatewayhub-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smsgatewayhub-com/well-known/smsgatewayhub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smsgatewayhub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/smsgatewayhub-com/hosts/smsgatewayhub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smsgatewayhub-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/smsgatewayhub-com/packages/smsgatewayhub-com-packages.yml
  title: ''
  type: Packages
  url: packages/smsgatewayhub-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.smsgatewayhub.com/trust-center
- group: build
  title: ''
  type: SDKs
  url: https://www.smsgatewayhub.com/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smsgatewayhub.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.smsgatewayhub.com/Account/Login
- group: company
  title: ''
  type: Blog
  url: https://www.smsgatewayhub.com/blog
- group: auth
  href: https://artifacts.apis.io/smsgatewayhub-com/security/smsgatewayhub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smsgatewayhub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smsgatewayhub.com/
- group: docs
  href: https://www.smsgatewayhub.com/
  title: ''
  type: Documentation
  url: https://www.smsgatewayhub.com/?utm_source=apis-io&utm_medium=directory&utm_campaign=launch
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.smsgatewayhub.com/free-sms-gateway-developer-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.smsgatewayhub.com/free-sms-gateway-developer-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smsgatewayhub.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smsgatewayhub.com/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.smsgatewayhub.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: SMSGatewayHub provides a cloud‑based SMS gateway platform that enables businesses to send and receive SMS messages globally. The service includes APIs for sending bulk SMS, managing contacts, tracking delivery status, and handling inbound messages. It supports integration with popular programming languages and offers features such as message scheduling, two‑way communication, and detailed analytics. The platform aims to simplify mobile communication for enterprises, developers, and marketers, ensuring reliable and scalable messaging solutions.
image: https://www.smsgatewayhub.com/Images/smsgatewayhub-home-page-og.png
json_schemas:
- name: GetApiMtSendsmsResponse
  property_count: 4
  slug: smsgatewayhub-com-get-api-mt-sendsms-response
- name: PostApiMtSendsmsRequest
  property_count: 2
  slug: smsgatewayhub-com-post-api-mt-sendsms-request
- name: PostApiMtSendsmsResponse
  property_count: 4
  slug: smsgatewayhub-com-post-api-mt-sendsms-response
- name: PostCpaasV1MessagesAshxRequest
  property_count: 4
  slug: smsgatewayhub-com-post-cpaas-v1-messages-ashx-request
- name: PostCpaasWhatsappCallsAshxRequest
  property_count: 12
  slug: smsgatewayhub-com-post-cpaas-whatsapp-calls-ashx-request
- name: PostTts3AdvancedRequest
  property_count: 7
  slug: smsgatewayhub-com-post-tts3-advanced-request
jsonld:
- class_count: 18
  name: Smsgatewayhub Com Context
  property_count: 41
  slug: smsgatewayhub-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.smsgatewayhub.com requiring an API key.
  name: SMSGatewayHub MCP Server
  slug: smsgatewayhub-com-mcp-yml
modified: '2026-12-12'
name: SMSGatewayHub
nav: Providers
network: true
overview: 'SMSGatewayHub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Messaging, and Cloud.


  The SMSGatewayHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SMSGatewayHub''s developer surface includes engineering blog, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: SMSGatewayHub Plans Pricing
  plan_count: 16
  slug: smsgatewayhub-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: SMSGatewayHub API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: smsgatewayhub-com-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 20.4
      score: 22.6
      weight: 0.15
    base: 40.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 34.9
    discoverability: 58.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMSGatewayHub Domain Security
  slug: smsgatewayhub-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: smsgatewayhub-com
tags:
- Company
- SMS
- Messaging
- Cloud
website: https://www.smsgatewayhub.com/
---
