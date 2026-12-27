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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public read‑only API for agent discovery and website content. Stable endpoints use /api/v1/.
  name: Tradehand Public API
  slug: tradehand-public-api
- baseURL: https://tradehand.com
  baseurl_source: declared
  description: Tradehand API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Tradehand API
  slug: tradehand-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/tradehand-com/plans/tradehand-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradehand-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tradehand-com/rules/tradehand-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tradehand-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tradehand-com/json-ld/tradehand-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradehand-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tradehand-com/vocabulary/tradehand-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradehand-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tradehand-com/data-model/tradehand-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradehand-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tradehand-com/conformance/tradehand-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradehand-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradehand-com/llms/tradehand-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradehand-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradehand-com/well-known/tradehand-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradehand-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradehand-com/hosts/tradehand-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradehand-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/tradehand-com/integrations/tradehand-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tradehand-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tradehand-com/vendors/tradehand-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradehand-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tradehand.com/pricing
- group: auth
  href: https://artifacts.apis.io/tradehand-com/security/tradehand-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradehand-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradehand.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tradehand.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradehand.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradehand.com/terms
- group: other
  title: ''
  type: Developers
  url: https://tradehand.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tradehand.com/.well-known/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://tradehand.com/developers
- group: operate
  title: ''
  type: Support
  url: https://tradehand.com/contact
- group: company
  title: ''
  type: Blog
  url: https://tradehand.com/blog/property
created: '2026-11-26'
description: Tradehand is a UK marketplace that connects homeowners and landlords with local tradespeople such as electricians, plumbers, heating engineers, handymen and builders. Users can request a price for a job, receive a free quote and then book a vetted professional to complete the work. The platform also offers tools for tradespeople to manage jobs, payments and customer communication, aiming to simplify the process of finding and hiring local services.
image: https://tradehand.com/social-card?v=2026-10-09-site-colours&title=Book+local+trades.&hero=%2Fimages%2Ffeatures%2Fhome-share-repair-chat.webp
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: tradehand-com-post-api-mcp-request
- name: PostApiV1StatusRequest
  property_count: 4
  slug: tradehand-com-post-api-v1-status-request
- name: PostPartnerLarkmoorV1OrdersRequest
  property_count: 10
  slug: tradehand-com-post-partner-larkmoor-v1-orders-request
- name: PostPartnerLarkmoorV1OrdersResponse
  property_count: 1
  slug: tradehand-com-post-partner-larkmoor-v1-orders-response
jsonld:
- class_count: 4
  name: Tradehand Com Context
  property_count: 13
  slug: tradehand-com-context
layout: provider
modified: '2026-11-26'
name: Tradehand
nav: Providers
network: true
overview: 'Tradehand is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Homeowners, Tradespeople, United Kingdom, and Services.


  The Tradehand catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tradehand''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, and 16 more developer resources.'
plans:
- name: Tradehand Plans Pricing
  plan_count: 2
  slug: tradehand-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Tradehand API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: tradehand-com-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tradehand Domain Security
  slug: tradehand-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tradehand-com
tags:
- Marketplace
- Homeowners
- Tradespeople
- United Kingdom
- Services
website: https://tradehand.com/
---
