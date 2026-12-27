---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Undocumented internal oEmbed endpoint backing the Nfinite applications. Returns embeddable representations of product visuals. Requires an opaque `token` query parameter plus a resource `url`; there i
  name: Nfinite oEmbed
  slug: nfinite-oembed
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/nfinite/security/nfinite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nfinite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nfinite.app/
- group: company
  title: ''
  type: Blog
  url: https://www.nfinite.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nfinite.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nfinite.app/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://my.nfinite.app/
- group: commercial
  href: https://artifacts.apis.io/nfinite/terms/nfinite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nfinite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nfinite/privacy/nfinite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nfinite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nfinite/eligibility/nfinite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nfinite-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nfinite/data-license/nfinite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nfinite-data-license.yml
created: '2026-07-17'
description: Nfinite (formerly Hubstairs) is a visual intelligence platform for the digital shelf. It helps consumer brands and retailers automatically analyze, generate, and monitor compliant product visuals — detecting visual compliance gaps across every retailer and brand and fixing them at scale using AI-generated 3D and synthetic product imagery. The product is delivered as a web application (my.nfinite.app) rather than a public developer API; no OpenAPI, developer portal, or published documentation exists at the time of enrichment. Backed by Insight Partners.
image: https://cdn.prod.website-files.com/63ebb9bcdb3fa05b439326d3/6a3a44ec48916bf40cbc2d69_Website%20Banner.png
layout: provider
modified: '2026-07-20'
name: Nfinite
nav: Providers
network: true
overview: 'Nfinite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual Intelligence, Digital Shelf, Product Imagery, and Retail.


  Nfinite''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nfinite/nfinite-2026-08-07T185225.png
security:
- kind: authentication
  name: Nfinite Authentication
  slug: nfinite-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nfinite Domain Security
  slug: nfinite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nfinite
tags:
- Company
- Visual Intelligence
- Digital Shelf
- Product Imagery
- Retail
- E-Commerce
- Artificial Intelligence
- Content Generation
website: https://www.nfinite.app/
---
