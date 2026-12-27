---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Superpractice platform, documented at the developer portal.
  name: Superpractice API
  slug: superpractice-api
- baseURL: https://app.superpractice.com
  baseurl_source: declared
  description: Superpractice API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Superpractice API
  slug: superpractice-com-api
artifact_total: 11
asyncapis:
- description: ''
  name: Superpractice Com Webhooks
  slug: superpractice-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/superpractice-com/plans/superpractice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superpractice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superpractice-com/rules/superpractice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/superpractice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/superpractice-com/json-ld/superpractice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superpractice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/superpractice-com/vocabulary/superpractice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superpractice-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superpractice-com/asyncapi/superpractice-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/superpractice-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/superpractice-com/data-model/superpractice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superpractice-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/superpractice-com/changelog/superpractice-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superpractice-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/superpractice-com/conformance/superpractice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superpractice-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superpractice-com/llms/superpractice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superpractice-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/superpractice-com/well-known/superpractice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superpractice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/superpractice-com/hosts/superpractice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superpractice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/superpractice-com/vendors/superpractice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superpractice-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.superpractice.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://superpractice.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superpractice.com/voice-agent-setup
- group: auth
  href: https://artifacts.apis.io/superpractice-com/security/superpractice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superpractice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superpractice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superpractice.com
- group: commercial
  title: ''
  type: Pricing
  url: https://superpractice.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superpractice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superpractice.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://superpractice.com/support
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.superpractice.com/api/mcp
  - status: 200
    url: https://superpractice.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Superpractice provides an AI‑driven client acquisition platform for law firms. It runs advertising, website content, lead intake, follow‑up calls and meeting scheduling, while AI agents work alongside the firm’s team and integrate with tools such as Clio, PracticePanther and Filevine. The service is offered month‑to‑month with no long‑term contract.
image: https://superpractice.com/superpractice-share-v4.png
json_schemas:
- name: GetApiWebhooksMattersWebhooktokenResponse
  property_count: 2
  slug: superpractice-com-get-api-webhooks-matters-webhooktoken-response
- name: PostApiWebhooksContactsWebhooktokenRequest
  property_count: 7
  slug: superpractice-com-post-api-webhooks-contacts-webhooktoken-request
- name: PostApiWebhooksContactsWebhooktokenResponse
  property_count: 4
  slug: superpractice-com-post-api-webhooks-contacts-webhooktoken-response
- name: PostApiWebhooksMattersWebhooktokenRequest
  property_count: 6
  slug: superpractice-com-post-api-webhooks-matters-webhooktoken-request
jsonld:
- class_count: 4
  name: Superpractice Com Context
  property_count: 17
  slug: superpractice-com-context
layout: provider
modified: '2026-11-26'
name: Superpractice
nav: Providers
network: true
overview: 'Superpractice is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Client Acquisition, AI Marketing, Legal CRM, Advertising, and Video Production.


  The Superpractice catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Superpractice''s developer surface includes changelog, engineering blog, getting-started guide, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Superpractice Plans Pricing
  plan_count: 3
  slug: superpractice-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Superpractice API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: superpractice-com-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.5
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 37.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superpractice Domain Security
  slug: superpractice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superpractice-com
tags:
- Client Acquisition
- AI Marketing
- Legal CRM
- Advertising
- Video Production
- Privacy
website: https://superpractice.com/
---
