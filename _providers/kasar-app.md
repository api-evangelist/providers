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
  - rate-limits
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Kasar API lets external systems read and write records of a Kasar workspace. JSON over HTTPS, authenticated via integration key.
  name: Kasar API
  slug: api
- baseURL: https://platform.kasar.app
  baseurl_source: declared
  description: 'Kasar API as documented publicly: 43 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Kasar API
  slug: kasar-app-api
artifact_total: 15
asyncapis:
- description: ''
  name: Kasar App Webhooks
  slug: kasar-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kasar-app/capabilities/kasar-app-capability-edges.yml
  title: Kasar Business Capability Map
  type: CapabilityMap
  url: capabilities/kasar-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/kasar-app/rate-limits/kasar-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kasar-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kasar-app/plans/kasar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kasar-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/rules/kasar-app-rules.yml
  title: ''
  type: Spectral
  url: rules/kasar-app-rules.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/json-ld/kasar-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kasar-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/kasar-app/vocabulary/kasar-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kasar-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/asyncapi/kasar-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kasar-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/data-model/kasar-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kasar-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/conventions/kasar-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kasar-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/conventions/kasar-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kasar-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kasar-app/authentication/kasar-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kasar-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/kasar-app/conformance/kasar-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kasar-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kasar-app/llms/kasar-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kasar-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/kasar-app/well-known/kasar-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kasar-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/kasar-app/hosts/kasar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kasar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kasar-app/vendors/kasar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kasar-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://kasar.app/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kasar.app/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kasar.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kasar.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://kasar.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kasar.app/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kasar.app/docs/mcp/setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kasar.app/
- group: auth
  href: https://artifacts.apis.io/kasar-app/security/kasar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kasar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kasar.app/
- group: auth
  href: https://artifacts.apis.io/kasar-app/security/kasar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kasar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kasar.app/
created: '2026-11-13'
description: Kasar is an AI‑native CRM platform based in Paris that automates sales workflows by capturing emails, calls, meetings and messages, updating records in real time, and providing AI assistants like Leo to help teams prioritize prospects. It integrates with tools such as Airtable, Notion, Google Sheets, PostgreSQL and Supabase, and offers customizable pricing plans for teams of various sizes. The platform emphasizes data ownership, automation, and AI‑driven insights to boost sales efficiency.
image: https://kasar.app/og/kasar-inbox-en.jpg
json_schemas:
- name: GetApiV1ObjectsResponse
  property_count: 1
  slug: kasar-app-get-api-v1-objects-response
- name: PatchWebhooksDestinationsIdRequest
  property_count: 5
  slug: kasar-app-patch-webhooks-destinations-id-request
- name: PostApiV1ObjectsContactsRecordsRequest
  property_count: 2
  slug: kasar-app-post-api-v1-objects-contacts-records-request
- name: PostApiV1WebhooksDestinationsRequest
  property_count: 4
  slug: kasar-app-post-api-v1-webhooks-destinations-request
- name: PostWebhooksDestinationsRequest
  property_count: 1
  slug: kasar-app-post-webhooks-destinations-request
- name: PutApiV1ObjectsContactsRecordsRequest
  property_count: 3
  slug: kasar-app-put-api-v1-objects-contacts-records-request
jsonld:
- class_count: 25
  name: Kasar App Context
  property_count: 18
  slug: kasar-app-context
layout: provider
modified: '2026-11-13'
name: Kasar
nav: Providers
network: true
overview: 'Kasar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, AI-native, Sales, Automation, and Software-as-a-Service.


  The Kasar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kasar''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Kasar Plans Pricing
  plan_count: 4
  slug: kasar-app-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 7
  name: Kasar Rate Limits
  slug: kasar-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Kasar API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: kasar-app-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 42.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.11
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kasar-app/kasar-app-2026-12-08T222501.png
security:
- kind: authentication
  name: Kasar Authentication
  slug: kasar-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kasar Domain Security
  slug: kasar-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kasar-app
tags:
- CRM
- AI-native
- Sales
- Automation
- Software-as-a-Service
website: https://kasar.app/
---
