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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bubblegoodsinc/llms/bubblegoodsinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bubblegoodsinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/bubblegoodsinc/well-known/bubblegoodsinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bubblegoodsinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/bubblegoodsinc/hosts/bubblegoodsinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bubblegoodsinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/bubblegoodsinc/vendors/bubblegoodsinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bubblegoodsinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bubblegoods.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bubblegoods.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bubblegoodsinc/security/bubblegoodsinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bubblegoodsinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bubblegoods.com
- group: commercial
  href: https://artifacts.apis.io/bubblegoodsinc/terms/bubblegoodsinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bubblegoodsinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bubblegoodsinc/privacy/bubblegoodsinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bubblegoodsinc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bubblegoodsinc/eligibility/bubblegoodsinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bubblegoodsinc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bubblegoodsinc/data-license/bubblegoodsinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bubblegoodsinc-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://bubblegoods.com/api/mcp
  - status: 200
    url: https://bubblegoods.com
  - status: 403
    url: https://equityzen.com/company/bubblegoodsinc
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Bubble Goods Inc. operates an online marketplace offering a curated selection of independent food and beverage products, including snacks, pantry staples, supplements, and beverages. The platform connects small makers with health‑conscious consumers across the United States, emphasizing clean‑ingredient, transparent sourcing, and a wide variety of specialty items. It provides a storefront for independent brands and a shopping experience for customers seeking high‑quality, ethically sourced food products.
image: https://cdn.shopify.com/s/files/1/2724/4716/files/og-cover-image-2x.jpg?v=1789077925
layout: provider
modified: '2026-10-06'
name: Bubblegoodsinc
nav: Providers
network: true
overview: Bubblegoodsinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Food, E-Commerce, and Health.
random_paper: 34
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bubblegoodsinc/bubblegoodsinc-2026-11-03T122730.png
security:
- kind: domain-security
  name: Bubblegoodsinc Domain Security
  slug: bubblegoodsinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bubblegoodsinc
tags:
- Company
- Marketplace
- Food
- E-Commerce
- Health
website: https://bubblegoods.com
---
