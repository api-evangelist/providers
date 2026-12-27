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
  - security
  - sandbox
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.firstdelivery.com
  baseurl_source: declared
  description: FIRST Delivery API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: FIRST Delivery API
  slug: first-api
artifact_total: 16
asyncapis:
- description: ''
  name: First Webhooks
  slug: first-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/first/plans/first-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/first-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/first/rules/first-rules.yml
  title: ''
  type: Spectral
  url: rules/first-rules.yml
- group: design
  href: https://artifacts.apis.io/first/json-ld/first-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/first-context.jsonld
- group: design
  href: https://artifacts.apis.io/first/vocabulary/first-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/first-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/first/asyncapi/first-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/first-webhooks.yml
- group: design
  href: https://artifacts.apis.io/first/data-model/first-data-model.yml
  title: ''
  type: DataModel
  url: data-model/first-data-model.yml
- group: operate
  href: https://artifacts.apis.io/first/changelog/first-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/first-changelog.yml
- group: start
  href: https://artifacts.apis.io/first/sandbox/first-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/first-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://firstdelivery.com/security/
- group: auth
  href: https://artifacts.apis.io/first/authentication/first-authentication.yml
  title: ''
  type: Authentication
  url: authentication/first-authentication.yml
- group: design
  href: https://artifacts.apis.io/first/conformance/first-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-conformance.yml
- group: agent
  href: https://artifacts.apis.io/first/llms/first-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-llms.txt
- group: auth
  href: https://artifacts.apis.io/first/well-known/first-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-security.txt
- group: agent
  href: https://artifacts.apis.io/first/well-known/first-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-well-known.yml
- group: other
  href: https://artifacts.apis.io/first/hosts/first-hosts.yml
  title: ''
  type: Hosts
  url: hosts/first-hosts.yml
- group: other
  href: https://artifacts.apis.io/first/vendors/first-vendors.yml
  title: ''
  type: Vendors
  url: vendors/first-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstdelivery.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.firstdelivery.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.firstdelivery.com
- group: auth
  title: ''
  type: Security
  url: https://firstdelivery.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstdelivery.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://firstdelivery.com/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.firstdelivery.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://firstdelivery.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.firstdelivery.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.firstdelivery.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.firstdelivery.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/first/security/first-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/first-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/first/security/first-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/first/security/first-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstdelivery.com/
created: '2026-12-16'
description: FIRST Delivery provides cloud‑based delivery management software for restaurants, ordering platforms, and delivery fleets. The platform offers a unified board for orders, drivers, delivery partners, and real‑time tracking, enabling businesses to coordinate eligible orders, dispatch drivers, and review operations. It supports both in‑house driver workflows and hybrid delivery models, with mobile apps for drivers and merchants, and integrates with popular ordering services.
image: https://firstdelivery.com/first-delivery-logo-blue.png
json_schemas:
- name: GetApiWebhooksResponse
  property_count: 10
  slug: first-get-api-webhooks-response
- name: PostApiDevicesReplacewithdeviceidResponse
  property_count: 17
  slug: first-post-api-devices-replacewithdeviceid-response
- name: PostApiWebhooksRequest
  property_count: 5
  slug: first-post-api-webhooks-request
- name: PostApiWebhooksResponse
  property_count: 8
  slug: first-post-api-webhooks-response
- name: PostDevicesDeviceidRequest
  property_count: 14
  slug: first-post-devices-deviceid-request
- name: PostDevicesDeviceidResponse
  property_count: 17
  slug: first-post-devices-deviceid-response
jsonld:
- class_count: 20
  name: First Context
  property_count: 54
  slug: first-context
layout: provider
modified: '2026-12-16'
name: FIRST Delivery
nav: Providers
network: true
overview: 'FIRST Delivery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, Software, Restaurant, Logistics, and Software-as-a-Service.


  The FIRST Delivery catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FIRST Delivery''s developer surface includes changelog, sandbox, authentication, support, pricing, engineering blog, getting-started guide, and 24 more developer resources.'
plans:
- name: FIRST Delivery Plans Pricing
  plan_count: 2
  slug: first-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: FIRST Delivery API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: first-rules
scopes:
- name: FIRST Delivery Scopes
  scope_count: 0
  slug: first-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.54
      facet: regulatory
      mean: 15.1
      score: 45.4
      weight: 0.15
    base: 47.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 33.6
    developer_ergonomics: 53.5
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 51.6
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
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FIRST Delivery Authentication
  slug: first-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FIRST Delivery Domain Security
  slug: first-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FIRST Delivery Vulnerability Disclosure
  slug: first-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FIRST Delivery Trust Center
  slug: first-trust-center
  summary_line: PCI DSS, GDPR
slug: first
tags:
- Delivery
- Software
- Restaurant
- Logistics
- Software-as-a-Service
website: https://firstdelivery.com/
---
