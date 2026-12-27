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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer reference for WhizzyCommerce API.
  name: WhizzyCommerce API
  slug: whizzycommerce-api
- baseURL: https://app.whizzycommerce.com
  baseurl_source: declared
  description: WhizzyCommerce API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: WhizzyCommerce API
  slug: whizzycommerce-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/whizzycommerce-com/plans/whizzycommerce-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whizzycommerce-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whizzycommerce-com/rules/whizzycommerce-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whizzycommerce-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whizzycommerce-com/json-ld/whizzycommerce-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whizzycommerce-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/whizzycommerce-com/vocabulary/whizzycommerce-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whizzycommerce-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whizzycommerce-com/data-model/whizzycommerce-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whizzycommerce-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/whizzycommerce-com/cli/whizzycommerce-com-cli.yml
  title: ''
  type: CLI
  url: cli/whizzycommerce-com-cli.yml
- group: design
  href: https://artifacts.apis.io/whizzycommerce-com/conformance/whizzycommerce-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whizzycommerce-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whizzycommerce-com/llms/whizzycommerce-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whizzycommerce-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whizzycommerce-com/well-known/whizzycommerce-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whizzycommerce-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/whizzycommerce-com/hosts/whizzycommerce-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whizzycommerce-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whizzycommerce.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whizzycommerce.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://whizzycommerce.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://whizzycommerce.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whizzycommerce.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://whizzycommerce.com/developers/releases
- group: company
  title: ''
  type: Blog
  url: https://whizzycommerce.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://whizzycommerce.com/developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://whizzycommerce.com/developers/start
- group: auth
  href: https://artifacts.apis.io/whizzycommerce-com/security/whizzycommerce-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whizzycommerce-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whizzycommerce.com/
coverage:
  checked: '2026-11-28'
  detail: The developer reference page provides HTML docs but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://whizzycommerce.com/developers/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WhizzyCommerce is an AI‑powered ecommerce platform that lets anyone create an online store for free until they start selling. It offers a zero‑cost tier with a 1.5% transaction fee, AI‑driven product recommendations, real‑time inventory management, and a simple drag‑and‑drop shop builder. Built in Portugal, the service integrates with Stripe for payments and provides multilingual support across English, Portuguese, Spanish, Italian and French. The platform aims to empower small businesses and creators to launch and grow their digital storefronts without upfront costs.
image: https://whizzycommerce.com/opengraph-image
json_schemas:
- name: PostHooksEventRequest
  property_count: 6
  slug: whizzycommerce-com-post-hooks-event-request
- name: PostHooksInstallRequest
  property_count: 6
  slug: whizzycommerce-com-post-hooks-install-request
- name: PostHooksPaymentCheckResponse
  property_count: 2
  slug: whizzycommerce-com-post-hooks-payment-check-response
- name: PostHooksPaymentStartRequest
  property_count: 11
  slug: whizzycommerce-com-post-hooks-payment-start-request
- name: PostHooksShippingQuoteRequest
  property_count: 4
  slug: whizzycommerce-com-post-hooks-shipping-quote-request
- name: PostHooksSmsSendRequest
  property_count: 5
  slug: whizzycommerce-com-post-hooks-sms-send-request
jsonld:
- class_count: 13
  name: Whizzycommerce Com Context
  property_count: 34
  slug: whizzycommerce-com-context
layout: provider
modified: '2026-11-28'
name: WhizzyCommerce
nav: Providers
network: true
overview: 'WhizzyCommerce is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ecommerce Platform, AI Assistant, and European Merchant.


  The WhizzyCommerce catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WhizzyCommerce''s developer surface includes CLI, pricing, documentation, changelog, engineering blog, API reference, getting-started guide, and 14 more developer resources.'
plans:
- name: WhizzyCommerce Plans Pricing
  plan_count: 2
  slug: whizzycommerce-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: WhizzyCommerce API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: whizzycommerce-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    base: 36.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WhizzyCommerce Domain Security
  slug: whizzycommerce-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whizzycommerce-com
tags:
- Ecommerce Platform
- AI Assistant
- European Merchant
website: https://whizzycommerce.com/
---
