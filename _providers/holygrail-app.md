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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://my.holygrail.app
  baseurl_source: declared
  description: Holy Grail (Holy Grail GmbH) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Holy Grail (Holy Grail GmbH) API
  slug: holygrail-app-api
artifact_total: 12
asyncapis:
- description: ''
  name: Holygrail App Webhooks
  slug: holygrail-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/holygrail-app/plans/holygrail-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/holygrail-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/holygrail-app/rules/holygrail-app-rules.yml
  title: ''
  type: Spectral
  url: rules/holygrail-app-rules.yml
- group: design
  href: https://artifacts.apis.io/holygrail-app/json-ld/holygrail-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/holygrail-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/holygrail-app/vocabulary/holygrail-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/holygrail-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/holygrail-app/asyncapi/holygrail-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/holygrail-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/holygrail-app/data-model/holygrail-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/holygrail-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/holygrail-app/conformance/holygrail-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/holygrail-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/holygrail-app/well-known/holygrail-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holygrail-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/holygrail-app/hosts/holygrail-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holygrail-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/holygrail-app/vendors/holygrail-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/holygrail-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.holygrail.app/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.holygrail.app/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://my.holygrail.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.holygrail.app/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.holygrail.app/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.holygrail.app/docs-categories/getting-started
- group: auth
  href: https://artifacts.apis.io/holygrail-app/security/holygrail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holygrail-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.holygrail.app
- group: docs
  title: ''
  type: Documentation
  url: https://www.holygrail.app/docs/api-overview/
coverage:
  checked: '2026-12-15'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.holygrail.app/docs/api-overview/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Holy Grail GmbH, operating under the Holy Grail brand, provides an AI-powered assistant for businesses. Based in Stuttgart, Germany, the platform integrates with websites, WhatsApp, Instagram, and phone channels to deliver round‑the‑clock customer support. It leverages proprietary large language models trained on a company’s own content, documents and FAQs, offering customizable, privacy‑first interactions without code. The service aims to improve response times, reduce support costs, and enhance user experience across multiple digital touchpoints.
image: https://www.holygrail.app/wp-content/uploads/2025/11/Holygrail-OG-image.jpg
json_schemas:
- name: GetApiBookingsResponse
  property_count: 3
  slug: holygrail-app-get-api-bookings-response
- name: GetApiFormSubmissionsResponse
  property_count: 3
  slug: holygrail-app-get-api-form-submissions-response
- name: PostApiKnowledgeSourcesDocumentKnowledgesourceuuidResponse
  property_count: 9
  slug: holygrail-app-post-api-knowledge-sources-document-knowledgesourceuuid-response
- name: PostApiKnowledgeSourcesFaqKnowledgesourceuuidRequest
  property_count: 4
  slug: holygrail-app-post-api-knowledge-sources-faq-knowledgesourceuuid-request
- name: PostApiKnowledgeSourcesFaqKnowledgesourceuuidResponse
  property_count: 7
  slug: holygrail-app-post-api-knowledge-sources-faq-knowledgesourceuuid-response
- name: PostApiKnowledgeSourcesTextSnippetKnowledgesourceRequest
  property_count: 3
  slug: holygrail-app-post-api-knowledge-sources-text-snippet-knowledgesource-request
jsonld:
- class_count: 15
  name: Holygrail App Context
  property_count: 14
  slug: holygrail-app-context
layout: provider
modified: '2026-12-15'
name: Holy Grail (Holy Grail GmbH)
nav: Providers
network: true
overview: 'Holy Grail (Holy Grail GmbH) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Assistant, Customer Service, Chatbots, GDPR, and E-Commerce.


  The Holy Grail (Holy Grail GmbH) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Holy Grail (Holy Grail GmbH)''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Holy Grail (Holy Grail GmbH) Plans Pricing
  plan_count: 8
  slug: holygrail-app-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Holy Grail (Holy Grail GmbH) API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: holygrail-app-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 17.9
      score: 19.0
      weight: 0.15
    base: 35.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Holy Grail (Holy Grail GmbH) Domain Security
  slug: holygrail-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: holygrail-app
tags:
- AI Assistant
- Customer Service
- Chatbots
- GDPR
- E-Commerce
- No-Code
website: https://www.holygrail.app
---
