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
  band: agent-aware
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/caba/security/caba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caba-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/caba/well-known/caba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caba-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.cabadesign.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cabadesign.co/policies/privacy-policy
- group: other
  href: https://artifacts.apis.io/caba/privacy/caba-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caba-privacy-policy.yml
created: '2026-07-17'
description: CABA Design Co. is a direct-to-consumer home-furnishings company building the next generation of furniture brands powered by community and technology. It develops sustainable, high-quality furniture and gives customers choice through customization and modularity, selling directly through its Shopify-hosted storefront at cabadesign.co under the tagline "Your Home. Your Way." Caba was surfaced as a portfolio lead and added to the API Evangelist network as a company stub; it publishes a consumer e-commerce storefront and does not currently expose a first-party developer API, SDK, or developer portal. This profile captures the identity, storefront, and domain/security posture verified during enrichment.
image: https://cabadesign.co/cdn/shop/files/caba_hp_bnr01_v2_eb793e85-597c-4c83-8981-767090f44371.jpg?v=1752698436
layout: provider
modified: '2026-07-18'
name: Caba
nav: Providers
network: true
overview: Caba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Furniture, Home Goods, Home Furnishings, and Direct to Consumer.
random_paper: 31
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caba/caba-2026-08-07T162856.png
security:
- kind: domain-security
  name: Caba Domain Security
  slug: caba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caba
tags:
- Company
- Furniture
- Home Goods
- Home Furnishings
- Direct to Consumer
- E-Commerce
- Consumer Products
- Design
website: https://www.cabadesign.co
---
