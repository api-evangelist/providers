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
  href: https://artifacts.apis.io/proudly/security/proudly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proudly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/proudly/well-known/proudly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proudly-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://proudly.com/
- group: company
  title: ''
  type: Blog
  url: https://www.proudly.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.proudly.com/pages/faqs
- group: start
  title: ''
  type: SignUp
  url: https://www.proudly.com/account/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proudly.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proudly.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/proudly/terms/proudly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proudly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proudly/privacy/proudly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proudly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proudly/eligibility/proudly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/proudly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/proudly/data-license/proudly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proudly-data-license.yml
created: '2026-07-17'
description: Proudly is a direct-to-consumer baby care brand, co-founded by Dwyane Wade and Gabrielle Union, that centers the unique skin and hair needs of Black and Brown babies to make products better for all. Its Shopify-hosted storefront sells skincare (balms, washes, oils), hair care, baby wipes, absorbent diapers, bath and body kits, apparel and gift bundles under a "No Sketchy Stuff" ingredient-transparency commitment. Backed by Initialized Capital (via A-Frame Brands), Atacama Ventures and VMG Partners. Proudly is a consumer commerce company with no public developer API or SDK program; the only machine surface is its Shopify Customer Account OpenID/OAuth well-known configuration.
image: https://www.proudly.com/cdn/shop/files/proudly-meta.jpg
layout: provider
modified: '2026-07-20'
name: Proudly
nav: Providers
network: true
overview: 'Proudly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Baby Care, E-Commerce, and Retail.


  Proudly''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proudly/proudly-2026-09-02T152234.png
security:
- kind: domain-security
  name: Proudly Domain Security
  slug: proudly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proudly
tags:
- Company
- Consumer
- Baby Care
- E-Commerce
- Retail
- Direct to Consumer
- Skincare
- Shopify
website: https://proudly.com/
---
