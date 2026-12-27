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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GetCurrentOffer API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GetCurrentOffer API
  slug: getcurrentoffer-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/getcurrentoffer-com/plans/getcurrentoffer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcurrentoffer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getcurrentoffer-com/rules/getcurrentoffer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getcurrentoffer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getcurrentoffer-com/json-ld/getcurrentoffer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getcurrentoffer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getcurrentoffer-com/vocabulary/getcurrentoffer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getcurrentoffer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getcurrentoffer-com/data-model/getcurrentoffer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getcurrentoffer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getcurrentoffer-com/conformance/getcurrentoffer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcurrentoffer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getcurrentoffer-com/llms/getcurrentoffer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcurrentoffer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getcurrentoffer-com/well-known/getcurrentoffer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcurrentoffer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcurrentoffer-com/hosts/getcurrentoffer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcurrentoffer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcurrentoffer-com/vendors/getcurrentoffer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcurrentoffer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcurrentoffer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcurrentoffer.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getcurrentoffer.com/pricing
- group: start
  title: ''
  type: Login
  url: https://getcurrentoffer.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://getcurrentoffer.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://getcurrentoffer.com/blog
- group: auth
  href: https://artifacts.apis.io/getcurrentoffer-com/security/getcurrentoffer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcurrentoffer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcurrentoffer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getcurrentoffer.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getcurrentoffer.com/api-keys
- group: start
  title: ''
  type: GettingStarted
  url: https://getcurrentoffer.com/api-keys
created: '2026-11-09'
description: GetCurrentOffer provides a platform that helps consumers find the best ways to save money at various stores by comparing card offers, cashback rates, and promotions. The service aggregates offers from multiple sources, allowing users to search for stores, view current deals, and receive personalized recommendations before making a purchase. It includes features such as offer tracking, methodology explanations, and a developer API for integration. The site also offers a blog, privacy policy, terms, and accessibility information, emphasizing transparency and user control over their savings.
image: https://getcurrentoffer.com/opengraph-image?eb10a30b8e3f57d1
json_schemas:
- name: GetApiV1OffersResponse
  property_count: 1
  slug: getcurrentoffer-com-get-api-v1-offers-response
- name: PostMcpRequest
  property_count: 8
  slug: getcurrentoffer-com-post-mcp-request
- name: PostMcpResponse
  property_count: 3
  slug: getcurrentoffer-com-post-mcp-response
jsonld:
- class_count: 3
  name: Getcurrentoffer Com Context
  property_count: 10
  slug: getcurrentoffer-com-context
layout: provider
modified: '2026-11-09'
name: GetCurrentOffer
nav: Providers
network: true
overview: 'GetCurrentOffer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Savings, Shopping, Offers, and Consumer.


  The GetCurrentOffer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetCurrentOffer''s developer surface includes pricing, changelog, engineering blog, documentation, API reference, getting-started guide, and 15 more developer resources.'
plans:
- name: GetCurrentOffer Plans Pricing
  plan_count: 3
  slug: getcurrentoffer-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: GetCurrentOffer API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: getcurrentoffer-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 35.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.7
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 36.6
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
screenshot: https://apis.io/screenshots/getcurrentoffer-com/getcurrentoffer-com-2026-12-08T212027.png
security:
- kind: domain-security
  name: GetCurrentOffer Domain Security
  slug: getcurrentoffer-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getcurrentoffer-com
tags:
- Finance
- Savings
- Shopping
- Offers
- Consumer
website: https://getcurrentoffer.com/
---
