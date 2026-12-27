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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.getclearstream.com/v1
  baseurl_source: declared
  description: 'Clearstream API as documented publicly: 52 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Clearstream API
  slug: clearstream-io-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/clearstream-io/capabilities/clearstream-io-capability-edges.yml
  title: Clearstream Business Capability Map
  type: CapabilityMap
  url: capabilities/clearstream-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clearstream-io/plans/clearstream-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearstream-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearstream-io/rules/clearstream-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clearstream-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clearstream-io/json-ld/clearstream-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearstream-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearstream-io/vocabulary/clearstream-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearstream-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clearstream-io/data-model/clearstream-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearstream-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearstream-io/conformance/clearstream-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearstream-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearstream-io/llms/clearstream-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearstream-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/clearstream-io/well-known/clearstream-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearstream-io-help-security.txt
- group: auth
  href: https://artifacts.apis.io/clearstream-io/well-known/clearstream-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearstream-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/clearstream-io/well-known/clearstream-io-api-getclearstream-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearstream-io-api-getclearstream-com-security.txt
- group: agent
  href: https://artifacts.apis.io/clearstream-io/well-known/clearstream-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearstream-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearstream-io/hosts/clearstream-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearstream-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearstream-io/vendors/clearstream-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearstream-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clearstream.io
- group: start
  title: ''
  type: SignUp
  url: https://app.clearstream.io/signup
- group: operate
  title: ''
  type: ChangeLog
  url: https://clearstream.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearstream
- group: auth
  href: https://artifacts.apis.io/clearstream-io/security/clearstream-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearstream-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearstream.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.clearstream.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://clearstream.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearstream.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearstream.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://clearstream.io/blog
- group: operate
  title: ''
  type: Support
  url: https://clearstream.io/customer-support
- group: operate
  title: ''
  type: Contact
  url: https://clearstream.io/contact
coverage:
  checked: '2026-11-16'
  detail: API documentation is provided as HTML pages without a machine‑readable OpenAPI/Swagger spec.
  evidence:
  - status: 200
    url: https://api-docs.clearstream.io
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Clearstream provides a church texting platform that enables congregations to send mass SMS, email, and multimedia messages to members. Features include mass texting, email campaigns, tap‑to‑connect tags, keyword‑based sign‑ups, video texting, automated workflows, short‑code messaging, custom microsites, inbox management, QR code generation, and link shortening. Integrations are available for Planning Center, Rock RMS, CCB/Pushpay, Breeze, Slack, Mailchimp, Zapier, and a public API for developers.
image: https://clearstream.io/img/asset/YXNzZXRzL21pc2Mvb2dfdjUucG5n/og_v5.png?w=1200&h=630&s=a2cabee0073d849cc110b50d8db81ed7
json_schemas:
- name: GetV1ThreadsResponse
  property_count: 10
  slug: clearstream-io-get-v1-threads-response
- name: GetV1ThreadsThreadidResponse
  property_count: 10
  slug: clearstream-io-get-v1-threads-threadid-response
- name: PostV1KeywordsRequest
  property_count: 7
  slug: clearstream-io-post-v1-keywords-request
- name: PostV1MessagesRequest
  property_count: 11
  slug: clearstream-io-post-v1-messages-request
- name: PostV1SubscribersBatchRequest
  property_count: 8
  slug: clearstream-io-post-v1-subscribers-batch-request
- name: PostV1ThreadsResponse
  property_count: 10
  slug: clearstream-io-post-v1-threads-response
jsonld:
- class_count: 25
  name: Clearstream Io Context
  property_count: 62
  slug: clearstream-io-context
layout: provider
modified: '2026-11-16'
name: Clearstream
nav: Providers
network: true
overview: 'Clearstream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Church, SMS, and Email.


  The Clearstream catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clearstream''s developer surface includes signup flow, changelog, documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Clearstream Plans Pricing
  plan_count: 10
  slug: clearstream-io-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Clearstream API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 5
  slug: clearstream-io-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 39.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 42.9
  previous_composite: 39.1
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clearstream Domain Security
  slug: clearstream-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clearstream-io
tags:
- Company
- Messaging
- Church
- SMS
- Email
website: https://clearstream.io/
---
