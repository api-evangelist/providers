---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for HawkShift platform, documented at the Developers portal.
  name: HawkShift API
  slug: hawkshift-api
- description: 'HawkShift API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HawkShift API
  slug: hawkshift-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/hawkshift-com/plans/hawkshift-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hawkshift-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hawkshift-com/rules/hawkshift-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hawkshift-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hawkshift-com/json-ld/hawkshift-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hawkshift-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hawkshift-com/vocabulary/hawkshift-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hawkshift-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hawkshift-com/data-model/hawkshift-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hawkshift-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hawkshift-com/conformance/hawkshift-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hawkshift-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hawkshift-com/well-known/hawkshift-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hawkshift-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hawkshift-com/hosts/hawkshift-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hawkshift-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hawkshift-com/vendors/hawkshift-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hawkshift-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://hawkshift.com/signin
- group: auth
  href: https://artifacts.apis.io/hawkshift-com/security/hawkshift-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hawkshift-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hawkshift.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hawkshift.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hawkshift.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hawkshift.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://hawkshift.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://hawkshift.com/contact
- group: company
  title: ''
  type: Blog
  url: https://hawkshift.com/research
- group: commercial
  title: ''
  type: Pricing
  url: https://hawkshift.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hawkshift.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hawkshift.com/privacy
coverage:
  checked: '2026-11-11'
  detail: Developers portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://hawkshift.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HawkShift builds generative AI for commerce. Its flagship, Concierge, is an AI shopping agent for online stores such as Shopify, WooCommerce, Magento, Wix and Squarespace. The platform offers a multimodal AI search engine, product recommendations, demand forecasting, and privacy‑preserving analytics, enabling merchants to automate shopper interactions and boost conversions across worldwide e‑commerce.
image: https://hawkshift.com/og-image.png
json_schemas:
- name: PostApiFuturehawkV1ConversationsRequest
  property_count: 1
  slug: hawkshift-com-post-api-futurehawk-v1-conversations-request
- name: PostStreamRequest
  property_count: 5
  slug: hawkshift-com-post-stream-request
- name: PostV1ConversationsIdStreamRequest
  property_count: 1
  slug: hawkshift-com-post-v1-conversations-id-stream-request
- name: PostV1WidgetTokensRequest
  property_count: 2
  slug: hawkshift-com-post-v1-widget-tokens-request
jsonld:
- class_count: 4
  name: Hawkshift Com Context
  property_count: 7
  slug: hawkshift-com-context
layout: provider
modified: '2026-11-11'
name: HawkShift
nav: Providers
network: true
overview: 'HawkShift is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, E-Commerce, Generative AI, and Shopping Assistant.


  The HawkShift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HawkShift''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: HawkShift Plans Pricing
  plan_count: 5
  slug: hawkshift-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: HawkShift API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: hawkshift-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 17.9
      score: 13.3
      weight: 0.15
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hawkshift-com/hawkshift-com-2026-12-08T214004.png
security:
- kind: domain-security
  name: HawkShift Domain Security
  slug: hawkshift-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hawkshift-com
tags:
- Artificial Intelligence
- Commerce
- E-Commerce
- Generative AI
- Shopping Assistant
website: https://hawkshift.com/
---
