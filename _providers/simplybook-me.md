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
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Admin API from SimplyBook.me — 2 operation(s) for admin.
  name: SimplyBook.me Admin API
  slug: simplybook-me-admin-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/simplybook-me/plans/simplybook-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplybook-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simplybook-me/rules/simplybook-me-rules.yml
  title: ''
  type: Spectral
  url: rules/simplybook-me-rules.yml
- group: design
  href: https://artifacts.apis.io/simplybook-me/json-ld/simplybook-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simplybook-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/simplybook-me/vocabulary/simplybook-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simplybook-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simplybook-me/data-model/simplybook-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simplybook-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/simplybook-me/conformance/simplybook-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplybook-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simplybook-me/llms/simplybook-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplybook-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/simplybook-me/well-known/simplybook-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplybook-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplybook-me/hosts/simplybook-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplybook-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplybook-me/vendors/simplybook-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplybook-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplybook.me/en/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://simplybook.me/en/legal/security
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/
- group: company
  title: ''
  type: Blog
  url: https://simplybook.me/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.simplybook.me/wiki/Getting_started
- group: docs
  title: ''
  type: Documentation
  url: https://help.simplybook.me/
- group: auth
  href: https://artifacts.apis.io/simplybook-me/security/simplybook-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplybook-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplybook.me
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simplybook.me/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://simplybook.me/en/api/developer-api/tab/guide_api
- group: commercial
  title: ''
  type: Pricing
  url: https://simplybook.me/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://simplybook.me/en/default/registration
- group: commercial
  href: https://artifacts.apis.io/simplybook-me/terms/simplybook-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simplybook-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simplybook-me/eligibility/simplybook-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simplybook-me-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simplybook-me/ai-preferences/simplybook-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simplybook-me-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simplybook-me/data-license/simplybook-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simplybook-me-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Help center API page provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://help.simplybook.me/wiki/API
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: SimplyBook.me provides an online appointment booking system for businesses of all sizes, offering features such as calendar synchronization, payment processing, AI voice booking, and extensive integrations with tools like Zapier, Facebook, and Instagram. The platform serves industries ranging from beauty and wellness to education, medical services, and fitness, delivering customizable booking pages, automated reminders, and analytics to help businesses streamline client scheduling and improve operational efficiency.
json_schemas:
- name: PostAdminWebhooksRequest
  property_count: 2
  slug: simplybook-me-post-admin-webhooks-request
- name: PostAdminWebhooksResponse
  property_count: 5
  slug: simplybook-me-post-admin-webhooks-response
jsonld:
- class_count: 2
  name: Simplybook Me Context
  property_count: 5
  slug: simplybook-me-context
layout: provider
modified: '2026-10-13'
name: SimplyBook.me
nav: Providers
network: true
overview: 'SimplyBook.me is listed with 1 API on the [APIs.io](https://apis.io/) network: Admin API. Tagged areas include Scheduling, Software-as-a-Service, Booking, Integration, and Automation.


  The SimplyBook.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SimplyBook.me''s developer surface includes engineering blog, getting-started guide, documentation, API reference, pricing, signup flow, and 20 more developer resources.'
plans:
- name: SimplyBook.me Plans Pricing
  plan_count: 5
  slug: simplybook-me-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: SimplyBook.me API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: simplybook-me-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 37.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simplybook-me/simplybook-me-2026-11-03T143229.png
security:
- kind: domain-security
  name: SimplyBook.me Domain Security
  slug: simplybook-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simplybook-me
tags:
- Scheduling
- Software-as-a-Service
- Booking
- Integration
- Automation
website: https://simplybook.me
---
