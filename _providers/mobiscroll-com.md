---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Mobiscroll Connect provides a REST API for calendar integration, including OAuth, Calendars, Events, and Webhooks.
  name: Mobiscroll Connect API
  slug: mobiscroll-connect-api
- baseURL: https://connect.mobiscroll.com
  baseurl_source: declared
  description: 'Mobiscroll API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mobiscroll API
  slug: mobiscroll-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/mobiscroll-com/capabilities/mobiscroll-com-capability-edges.yml
  title: Mobiscroll Business Capability Map
  type: CapabilityMap
  url: capabilities/mobiscroll-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mobiscroll-com/plans/mobiscroll-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mobiscroll-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mobiscroll-com/rules/mobiscroll-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mobiscroll-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mobiscroll-com/json-ld/mobiscroll-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mobiscroll-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mobiscroll-com/vocabulary/mobiscroll-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mobiscroll-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mobiscroll-com/data-model/mobiscroll-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobiscroll-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://mobiscroll.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/authentication/mobiscroll-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobiscroll-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mobiscroll-com/conformance/mobiscroll-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobiscroll-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mobiscroll-com/llms/mobiscroll-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobiscroll-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobiscroll-com-security.txt
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobiscroll-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobiscroll-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobiscroll-com-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-demo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobiscroll-com-demo-security.txt
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mobiscroll-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/mobiscroll-com/well-known/mobiscroll-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobiscroll-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobiscroll-com/hosts/mobiscroll-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mobiscroll-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: http://status.mobiscroll.com
- group: start
  title: ''
  type: Login
  url: https://mobiscroll.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.mobiscroll.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://mobiscroll.com/releases
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/security/mobiscroll-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mobiscroll-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mobiscroll-com/security/mobiscroll-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobiscroll-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobiscroll.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mobiscroll.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mobiscroll.com/docs/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://mobiscroll.com/starttrial
- group: commercial
  title: ''
  type: Pricing
  url: https://mobiscroll.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.mobiscroll.com
- group: operate
  title: ''
  type: Support
  url: https://help.mobiscroll.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.mobiscroll.com/en/articles/1921626-privacy-policy
coverage:
  checked: '2026-11-18'
  detail: API host https://api.mobiscroll.com returns an empty response for openapi.json and no other machine‑readable spec was found despite probing common paths.
  evidence:
  - status: 200
    url: https://api.mobiscroll.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mobiscroll provides UI components and a Connect layer for building scheduling, booking, and calendar integration experiences. Since 2011, it offers flexible, accessible UI widgets for JavaScript, Angular, React, Vue and more, along with a REST API and SDKs to sync calendars across Google, Outlook, Apple and CalDAV. The platform serves thousands of customers worldwide, delivering customizable scheduling interfaces and calendar connectivity for SaaS, on‑prem and white‑label products.
image: https://img.mobiscroll.com/market/fb-home.png
json_schemas:
- name: GetEventsResponse
  property_count: 4
  slug: mobiscroll-com-get-events-response
- name: PostApiSubscribeWebhookResponse
  property_count: 5
  slug: mobiscroll-com-post-api-subscribe-webhook-response
- name: PostEventRequest
  property_count: 16
  slug: mobiscroll-com-post-event-request
- name: PostEventResponse
  property_count: 18
  slug: mobiscroll-com-post-event-response
- name: PutEventRequest
  property_count: 19
  slug: mobiscroll-com-put-event-request
- name: PutEventResponse
  property_count: 16
  slug: mobiscroll-com-put-event-response
jsonld:
- class_count: 9
  name: Mobiscroll Com Context
  property_count: 40
  slug: mobiscroll-com-context
layout: provider
modified: '2026-11-18'
name: Mobiscroll
nav: Providers
network: true
overview: 'Mobiscroll is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include UI, Scheduling, Calendar, JavaScript, and OpenAPI.


  The Mobiscroll catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mobiscroll''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Mobiscroll Plans Pricing
  plan_count: 7
  slug: mobiscroll-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Mobiscroll API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: mobiscroll-com-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 46.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 54.7
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mobiscroll Authentication
  slug: mobiscroll-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mobiscroll Domain Security
  slug: mobiscroll-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mobiscroll Vulnerability Disclosure
  slug: mobiscroll-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mobiscroll-com
tags:
- UI
- Scheduling
- Calendar
- JavaScript
- OpenAPI
website: https://mobiscroll.com/
---
