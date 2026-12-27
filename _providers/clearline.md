---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 39.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Clearline API provides programmatic access to CRM features such as lead management, communication handling, and appointment scheduling.
  name: Clearline API
  slug: clearline-api-2
- baseURL: https://api.live.useclearline.com
  baseurl_source: declared
  description: Clearline API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Clearline API
  slug: clearline-api
artifact_total: 12
asyncapis:
- description: ''
  name: Clearline Webhooks
  slug: clearline-webhooks
common:
- group: design
  href: https://artifacts.apis.io/clearline/rules/clearline-rules.yml
  title: ''
  type: Spectral
  url: rules/clearline-rules.yml
- group: design
  href: https://artifacts.apis.io/clearline/json-ld/clearline-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearline-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearline/vocabulary/clearline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearline-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clearline/asyncapi/clearline-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clearline-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clearline/data-model/clearline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearline-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearline/conventions/clearline-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clearline-conventions.yml
- group: design
  href: https://artifacts.apis.io/clearline/conventions/clearline-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearline-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clearline/authentication/clearline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearline-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearline/conformance/clearline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearline-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearline/llms/clearline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearline-llms.txt
- group: auth
  href: https://artifacts.apis.io/clearline/well-known/clearline-api-live-useclearline-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearline-api-live-useclearline-com-security.txt
- group: agent
  href: https://artifacts.apis.io/clearline/well-known/clearline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearline-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearline/hosts/clearline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearline-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearline/vendors/clearline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearline-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.useclearline.com/integrations/webhooks/configure
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useclearline.com/terms
- group: auth
  title: ''
  type: Security
  url: https://help.useclearline.com/workspace/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useclearline.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useclearline.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.useclearline.com/developers/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.useclearline.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.useclearline.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://help.useclearline.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://help.useclearline.com/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.useclearline.com/
- group: auth
  href: https://artifacts.apis.io/clearline/security/clearline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useclearline.com
coverage:
  checked: '2026-12-14'
  detail: Documentation is served as a JavaScript single-page app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://help.useclearline.com/api-reference/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Clearline is an AI-native CRM platform designed specifically for car dealerships. It leverages artificial intelligence to handle inbound calls, web chats, and follow‑up communications via phone, text, and email. The AI agent Luna automates lead nurturing and books sales and service appointments directly into dealership DMS and calendars, streamlining the sales funnel and improving customer engagement.
image: https://www.useclearline.com/opengraph-image
json_schemas:
- name: PatchWebhookSubscriptionsWebhookidRequest
  property_count: 4
  slug: clearline-patch-webhook-subscriptions-webhookid-request
- name: PostConversationsRequest
  property_count: 4
  slug: clearline-post-conversations-request
- name: PostViewsRequest
  property_count: 4
  slug: clearline-post-views-request
- name: PostViewsRequest2
  property_count: 8
  slug: clearline-post-views-request2
- name: PostWebhookSubscriptionsRequest
  property_count: 4
  slug: clearline-post-webhook-subscriptions-request
jsonld:
- class_count: 5
  name: Clearline Context
  property_count: 14
  slug: clearline-context
layout: provider
modified: '2026-12-14'
name: Clearline
nav: Providers
network: true
overview: 'Clearline is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, CRM, Automotive, and Sales Automation.


  The Clearline catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clearline''s developer surface includes authentication, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Clearline API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 4
  slug: clearline-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 33.6
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 39.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clearline Authentication
  slug: clearline-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Clearline Domain Security
  slug: clearline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clearline
tags:
- Company
- Artificial Intelligence
- CRM
- Automotive
- Sales Automation
website: https://useclearline.com
---
