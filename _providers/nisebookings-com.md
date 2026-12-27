---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: nisebookings Agentic Access
  operation_count: 13
  slug: nisebookings-com-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The availability API from nisebookings — 2 operation(s) for availability.
  name: nisebookings Availability API
  slug: nisebookings-com-availability-api
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The bookings API from nisebookings — 4 operation(s) for bookings.
  name: nisebookings Bookings API
  slug: nisebookings-com-bookings-api
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The catalogue API from nisebookings — 1 operation(s) for catalogue.
  name: nisebookings Catalogue API
  slug: nisebookings-com-catalogue-api
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The events API from nisebookings — 2 operation(s) for events.
  name: nisebookings Events API
  slug: nisebookings-com-events-api
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The packages API from nisebookings — 1 operation(s) for packages.
  name: nisebookings Packages API
  slug: nisebookings-com-packages-api
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The payments API from nisebookings — 1 operation(s) for payments.
  name: nisebookings Payments API
  slug: nisebookings-com-payments-api
- baseURL: https://app.nisebookings.com
  baseurl_source: declared
  description: The sandbox API from nisebookings — 1 operation(s) for sandbox.
  name: nisebookings Sandbox API
  slug: nisebookings-com-sandbox-api
artifact_total: 21
asyncapis:
- description: ''
  name: Nisebookings Com Webhooks
  slug: nisebookings-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nisebookings-com/capabilities/nisebookings-com-capability-edges.yml
  title: nisebookings Business Capability Map
  type: CapabilityMap
  url: capabilities/nisebookings-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nisebookings-com/agentic-access/nisebookings-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nisebookings-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nisebookings-com/plans/nisebookings-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nisebookings-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/rules/nisebookings-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nisebookings-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/json-ld/nisebookings-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nisebookings-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nisebookings-com/vocabulary/nisebookings-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nisebookings-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nisebookings-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/asyncapi/nisebookings-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nisebookings-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/data-model/nisebookings-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nisebookings-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/conventions/nisebookings-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nisebookings-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/conventions/nisebookings-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nisebookings-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/nisebookings-com/sandbox/nisebookings-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nisebookings-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nisebookings-com/authentication/nisebookings-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nisebookings-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/errors/nisebookings-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nisebookings-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nisebookings-com/conformance/nisebookings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nisebookings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nisebookings-com/llms/nisebookings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nisebookings-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nisebookings-com/hosts/nisebookings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nisebookings-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.nisebookings.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://guide.nisebookings.com/01-quickstart.html
- group: auth
  href: https://artifacts.apis.io/nisebookings-com/security/nisebookings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nisebookings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nisebookings.com/
- group: docs
  title: ''
  type: Documentation
  url: https://guide.nisebookings.com/
- group: docs
  title: ''
  type: APIReference
  url: https://guide.nisebookings.com/api/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://nisebookings.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nisebookings.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nisebookings.com/privacy
created: '2026-11-19'
description: NiseBookings provides a modern booking backend for developers and agencies, offering embeddable web components and a public REST API. It supports appointments, classes, events, and payments via Mollie, with a sandbox for testing. The platform includes admin tools, webhooks, and detailed documentation, targeting static and dynamic sites built with Astro, Next.js, WordPress, or plain HTML.
json_schemas:
- name: BookingResult
  property_count: 10
  slug: nisebookings-com-booking-result
- name: ItemInput
  property_count: 11
  slug: nisebookings-com-item-input
- name: PackageOverview
  property_count: 9
  slug: nisebookings-com-package-overview
- name: Quote
  property_count: 10
  slug: nisebookings-com-quote
- name: Service
  property_count: 24
  slug: nisebookings-com-service
- name: Tenant
  property_count: 13
  slug: nisebookings-com-tenant
jsonld:
- class_count: 17
  name: Nisebookings Com Context
  property_count: 102
  slug: nisebookings-com-context
layout: provider
modified: '2026-11-19'
name: nisebookings
nav: Providers
network: true
overview: 'nisebookings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Availability API, Bookings API, Catalogue API, and 4 more. Tagged areas include Booking, Software-as-a-Service, Scheduling, and Payments.


  The nisebookings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  nisebookings'' developer surface includes sandbox, authentication, getting-started guide, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: nisebookings Plans Pricing
  plan_count: 3
  slug: nisebookings-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: nisebookings API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 4
  slug: nisebookings-com-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 48.3
    discoverability: 60.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: nisebookings Authentication
  slug: nisebookings-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nisebookings Domain Security
  slug: nisebookings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: nisebookings-com-event-purchase
  slug: nisebookings-com-event-purchase
  url: https://artifacts.apis.io/nisebookings-com/skills/nisebookings-com-event-purchase.md
slug: nisebookings-com
tags:
- Booking
- Software-as-a-Service
- Scheduling
- Payments
website: https://nisebookings.com/
---
