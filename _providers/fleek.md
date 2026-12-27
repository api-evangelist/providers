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
    agentic_commerce: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fleek/security/fleek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinfleek.com
- group: company
  title: ''
  type: Blog
  url: https://joinfleek.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.joinfleek.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinfleek.myshopify.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinfleek.myshopify.com/pages/privacy
- group: start
  title: ''
  type: SignUp
  url: https://fleek-vendor.app.link/3JiH7nUYWIb
- group: other
  href: https://artifacts.apis.io/fleek/privacy/fleek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fleek-privacy-policy.yml
created: '2026-07-17'
description: Fleek is a B2B wholesale marketplace for vintage and secondhand clothing that connects resellers with a global network of verified suppliers, letting new resellers, full-time resellers, and retail businesses source pre-owned inventory in bulk at wholesale margins. The platform aggregates more than a thousand secondhand suppliers worldwide, handles discovery, ordering, and logistics through its website and mobile apps, and is backed by HV Capital. Fleek operates a consumer/reseller storefront (built on Shopify) and a separate vendor onboarding flow for suppliers; it does not currently publish a public developer API, SDKs, or API documentation. This profile was surfaced from the HV Capital portfolio and enriched from Fleek's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fleek.png
layout: provider
modified: '2026-07-19'
name: Fleek
nav: Providers
network: true
overview: 'Fleek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Wholesale, Vintage Clothing, and Secondhand.


  Fleek''s developer surface includes engineering blog, support, signup flow, and 5 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleek/fleek-2026-07-25T214729.png
security:
- kind: domain-security
  name: Fleek Domain Security
  slug: fleek-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fleek
tags:
- Company
- Marketplace
- Wholesale
- Vintage Clothing
- Secondhand
- Resale
- E-Commerce
- Fashion
website: https://joinfleek.com
---
