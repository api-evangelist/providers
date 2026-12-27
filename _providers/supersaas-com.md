---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SuperSaaS booking system, allowing creation and management of schedules, appointments, and resources.
  name: SuperSaaS API
  slug: supersaas-api
- baseURL: https://supersaas.com
  baseurl_source: declared
  description: SuperSaaS API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SuperSaaS API
  slug: supersaas-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Supersaas Com Webhooks
  slug: supersaas-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/supersaas-com/plans/supersaas-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supersaas-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/supersaas-com/rules/supersaas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/supersaas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/supersaas-com/json-ld/supersaas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/supersaas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/supersaas-com/vocabulary/supersaas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/supersaas-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/supersaas-com/asyncapi/supersaas-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/supersaas-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/supersaas-com/data-model/supersaas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supersaas-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.supersaas.com/info/disclosure_policy
- group: auth
  href: https://artifacts.apis.io/supersaas-com/authentication/supersaas-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supersaas-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/supersaas-com/conformance/supersaas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supersaas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/supersaas-com/llms/supersaas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supersaas-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/supersaas-com/well-known/supersaas-com-www-supersaas-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supersaas-com-www-supersaas-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/supersaas-com/well-known/supersaas-com-www-supersaas-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supersaas-com-www-supersaas-de-security.txt
- group: auth
  href: https://artifacts.apis.io/supersaas-com/well-known/supersaas-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supersaas-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/supersaas-com/well-known/supersaas-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supersaas-com-security.txt
- group: agent
  href: https://artifacts.apis.io/supersaas-com/well-known/supersaas-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supersaas-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/supersaas-com/hosts/supersaas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supersaas-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/supersaas-com/packages/supersaas-com-packages.yml
  title: ''
  type: SDKs
  url: packages/supersaas-com-packages.yml
- group: build
  href: https://artifacts.apis.io/supersaas-com/packages/supersaas-com-packages.yml
  title: ''
  type: Packages
  url: packages/supersaas-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.supersaas.com/info/doc/integration/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supersaas.com/info/terms
- group: operate
  title: ''
  type: Support
  url: https://www.supersaas.com/info/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.supersaas.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supersaas.com/info/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supersaas.com/info/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.supersaas.com/info/news
- group: start
  title: ''
  type: Login
  url: https://www.supersaas.com/dashboard/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.supersaas.com/info/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.supersaas.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.supersaas.com/info/doc/getting_started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SuperSaaS
- group: auth
  href: https://artifacts.apis.io/supersaas-com/security/supersaas-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supersaas-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supersaas-com/security/supersaas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supersaas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supersaas.com/
coverage:
  checked: '2026-11-26'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://www.supersaas.com/info/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: SuperSaaS provides an online booking system and appointment scheduling software that enables businesses to let clients book 24/7 with automatic reminders and online payments. The platform offers a free tier for up to 10 upcoming appointments and paid plans starting at $9 per month, featuring usage‑based pricing, unlimited staff, locations, and schedules. It supports integrations, detailed feature lists, and a comparison page with competitors.
image: https://static.supersaas.net/img/supersaas24_mark.png
json_schemas:
- name: PostApiBookingsRequest
  property_count: 1
  slug: supersaas-com-post-api-bookings-request
- name: PostApiIpnJsonRequest
  property_count: 7
  slug: supersaas-com-post-api-ipn-json-request
- name: PostApiIpnJsonResponse
  property_count: 2
  slug: supersaas-com-post-api-ipn-json-response
- name: PostApiIpnRequest
  property_count: 7
  slug: supersaas-com-post-api-ipn-request
- name: PostApiIpnResponse
  property_count: 2
  slug: supersaas-com-post-api-ipn-response
- name: PostApiSlotsRequest
  property_count: 1
  slug: supersaas-com-post-api-slots-request
jsonld:
- class_count: 18
  name: Supersaas Com Context
  property_count: 13
  slug: supersaas-com-context
layout: provider
modified: '2026-11-26'
name: SuperSaaS
nav: Providers
network: true
overview: 'SuperSaaS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Booking, Scheduling, Software-as-a-Service, and Appointments.


  The SuperSaaS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SuperSaaS''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, and 28 more developer resources.'
plans:
- name: SuperSaaS Plans Pricing
  plan_count: 12
  slug: supersaas-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: SuperSaaS API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 4
  slug: supersaas-com-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 46.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.19
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 33.7
    developer_ergonomics: 46.5
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 49.2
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SuperSaaS Authentication
  slug: supersaas-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SuperSaaS Domain Security
  slug: supersaas-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SuperSaaS Vulnerability Disclosure
  slug: supersaas-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: supersaas-com
tags:
- Company
- Booking
- Scheduling
- Software-as-a-Service
- Appointments
website: https://supersaas.com/
---
