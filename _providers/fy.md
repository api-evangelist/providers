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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.iamfy.co/blogs/inspiration.atom
- group: company
  title: ''
  type: Website
  url: https://iamfy.co
- group: operate
  title: ''
  type: HelpCenter
  url: https://iamfy.freshdesk.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.iamfy.co/blogs/inspiration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iamfy.co/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iamfy.co/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/fy/well-known/fy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fy/security/fy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fy/terms/fy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fy/privacy/fy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fy/eligibility/fy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fy/data-license/fy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fy-data-license.yml
created: '2026-07-17'
description: Fy! (iamfy.co) is an online marketplace for wall art and home decor, curating canvas prints, framed prints, gallery wall sets, and handmade UK-manufactured frames from a community of independent artists. The storefront runs on Shopify and offers an AI-powered "Advisor" tool for personalized wall-design recommendations, an art-for-business program, and an artists hub for creators. Fy was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. It publishes no first-party developer API; the only machine-readable surface reachable on the domain is the Shopify Customer Account OIDC/OAuth discovery served by the platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fy.png
layout: provider
modified: '2026-10-06'
name: Fy
nav: Providers
network: true
overview: 'Fy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, E-Commerce, Retail, and Wall Art.


  Fy''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fy/fy-2026-08-07T165531.png
security:
- kind: domain-security
  name: Fy Domain Security
  slug: fy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fy
tags:
- Company
- Marketplace
- E-Commerce
- Retail
- Wall Art
- Home Decor
- Consumer
- Shopify
website: https://iamfy.co
---
