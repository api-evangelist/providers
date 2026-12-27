---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 2
apis:
- description: API documentation for the Infumar influencer marketing platform.
  name: Infumar API
  slug: infumar-api
- baseURL: https://api.infumar.com
  baseurl_source: declared
  description: 'Infumar API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Infumar API
  slug: infumar-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/infumar-com/rules/infumar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/infumar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/infumar-com/json-ld/infumar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infumar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/infumar-com/vocabulary/infumar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infumar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infumar-com/data-model/infumar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infumar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/infumar-com/conformance/infumar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infumar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infumar-com/llms/infumar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infumar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/infumar-com/well-known/infumar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infumar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/infumar-com/hosts/infumar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infumar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/infumar-com/vendors/infumar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infumar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/infumar-com/security/infumar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infumar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infumar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://infumar.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infumar.com/kullanim-kosullari
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infumar.com/gizlilik-politikasi
- group: company
  title: ''
  type: Blog
  url: https://infumar.com/blog
- group: operate
  title: ''
  type: Support
  url: https://infumar.com/iletisim
created: '2026-11-12'
description: Infumar is Turkey’s leading influencer marketing platform that connects brands and agencies with verified influencers across Instagram, TikTok, and YouTube. It offers a pay‑per‑performance model with escrow payments, transparent pricing, real‑time campaign analytics, and a suite of tools for campaign creation, influencer selection, content approval, and performance tracking. The platform supports various sectors including fashion, beauty, food, travel, and technology, and integrates with major e‑commerce solutions like Shopify, WooCommerce, and IdeaSoft.
image: https://infumar.com/tr/opengraph-image-ds8rmm?915be07f321c518c
json_schemas:
- name: PostApiV1IntegrationsSyncProductsRequest
  property_count: 1
  slug: infumar-com-post-api-v1-integrations-sync-products-request
- name: PostIntegrationsSyncProductsRequest
  property_count: 14
  slug: infumar-com-post-integrations-sync-products-request
- name: PostIntegrationsTrackCancellationRequest
  property_count: 1
  slug: infumar-com-post-integrations-track-cancellation-request
- name: PostIntegrationsTrackRefundRequest
  property_count: 3
  slug: infumar-com-post-integrations-track-refund-request
- name: PostIntegrationsTrackSaleRequest
  property_count: 10
  slug: infumar-com-post-integrations-track-sale-request
- name: PostIntegrationsTrackSaleResponse
  property_count: 4
  slug: infumar-com-post-integrations-track-sale-response
jsonld:
- class_count: 7
  name: Infumar Com Context
  property_count: 12
  slug: infumar-com-context
layout: provider
modified: '2026-11-12'
name: Infumar
nav: Providers
network: true
overview: 'Infumar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Influencer Marketing, Software-as-a-Service, E‑commerce Integration, Turkish Market, and Advertising.


  The Infumar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Infumar''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Infumar API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: infumar-com-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infumar-com/infumar-com-2026-12-08T220538.png
security:
- kind: domain-security
  name: Infumar Domain Security
  slug: infumar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infumar-com
tags:
- Influencer Marketing
- Software-as-a-Service
- E‑commerce Integration
- Turkish Market
- Advertising
website: https://infumar.com/
---
