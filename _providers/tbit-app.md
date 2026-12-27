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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for TBit sales platform, documented at https://tbit.app/docs
  name: TBit API
  slug: tbit-api
- baseURL: https://rest-api.tbit.app
  baseurl_source: declared
  description: 'TBit API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: TBit API
  slug: tbit-app-api
artifact_total: 15
asyncapis:
- description: ''
  name: Tbit App Webhooks
  slug: tbit-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/tbit-app/plans/tbit-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tbit-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/rules/tbit-app-rules.yml
  title: ''
  type: Spectral
  url: rules/tbit-app-rules.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/json-ld/tbit-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tbit-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/tbit-app/vocabulary/tbit-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tbit-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/asyncapi/tbit-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tbit-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/data-model/tbit-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tbit-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/conventions/tbit-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tbit-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/conventions/tbit-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tbit-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tbit-app/authentication/tbit-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tbit-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/tbit-app/conformance/tbit-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tbit-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tbit-app/llms/tbit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tbit-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/tbit-app/mcp/tbit-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tbit-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tbit-app/well-known/tbit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tbit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/tbit-app/hosts/tbit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tbit-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tbit-app/vendors/tbit-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tbit-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tbit.app/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tbit.app/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tbit.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://tbit.app/docs
- group: company
  title: ''
  type: Blog
  url: https://tbit.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://tbit.app/inicio-rapido
- group: auth
  href: https://artifacts.apis.io/tbit-app/security/tbit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tbit-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tbit.app/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://tbit.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: TBit is a sales platform that integrates an AI agent to handle customer interactions on WhatsApp, Instagram, and Messenger. It offers catalog display, booking, and payment collection features, along with CRM tools and campaign management. The platform provides a free trial and tiered pricing for businesses seeking automated sales assistance.
image: https://tbit.app/api/og/content?title=The+sales+platform+that+sells+with+you.&eyebrow=Sales+platform+with+AI&variant=photo&highlight=sells+with+you&art=barberia&locale=en
json_schemas:
- name: GetV1CartsCodeResponse
  property_count: 9
  slug: tbit-app-get-v1-carts-code-response
- name: GetV1OtpTemplateResponse
  property_count: 1
  slug: tbit-app-get-v1-otp-template-response
- name: PostV1ContactsIdEventsRequest
  property_count: 5
  slug: tbit-app-post-v1-contacts-id-events-request
- name: PostV1OtpSendResponse
  property_count: 1
  slug: tbit-app-post-v1-otp-send-response
- name: PostV1OtpTemplateResponse
  property_count: 1
  slug: tbit-app-post-v1-otp-template-response
- name: PutV1ContactsResponse
  property_count: 3
  slug: tbit-app-put-v1-contacts-response
jsonld:
- class_count: 25
  name: Tbit App Context
  property_count: 31
  slug: tbit-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at tbit.app.
  name: TBit MCP Server
  slug: tbit-app-mcp-yml
modified: '2026-11-25'
name: TBit
nav: Providers
network: true
overview: 'TBit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Platform, AI Agents, Payments, CRM, and Catalog.


  The TBit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TBit''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: TBit Plans Pricing
  plan_count: 5
  slug: tbit-app-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TBit API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: tbit-app-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.62
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TBit Authentication
  slug: tbit-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TBit Domain Security
  slug: tbit-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tbit-app
tags:
- Sales Platform
- AI Agents
- Payments
- CRM
- Catalog
- Calendar
- Integration
website: https://tbit.app/
---
