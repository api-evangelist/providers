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
  url: https://branddu.com/blogs/noticias.atom
- group: company
  title: ''
  type: Website
  url: https://branddu.com
- group: company
  title: ''
  type: Blog
  url: https://branddu.com/blogs/noticias
- group: start
  title: ''
  type: SignUp
  url: https://branddu.com/account/register
- group: start
  title: ''
  type: Login
  url: https://branddu.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://branddu.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://branddu.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://co.linkedin.com/company/branddu
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/BrandduInc
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/branddu.inc/
- group: agent
  href: https://artifacts.apis.io/branddu/well-known/branddu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/branddu-well-known.yml
- group: auth
  href: https://artifacts.apis.io/branddu/security/branddu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/branddu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/branddu/terms/branddu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/branddu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/branddu/privacy/branddu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/branddu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/branddu/eligibility/branddu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/branddu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/branddu/data-license/branddu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/branddu-data-license.yml
created: '2026-07-17'
description: Branddu (Branddu Colombia / Branddu AI) is a B2B MerchTech platform that digitizes corporate merchandising and promotional-product procurement across Latin America. Operating in Colombia and Mexico, it centralizes the full purchasing workflow - product discovery, inventory, quotations, customization, online design, and checkout - through a single online catalog of more than 15,000 fully customizable products across 46+ categories. Branddu AI (formed via a merger with Reno) combines AI, proprietary software, and a regional supplier network to simplify how companies source branded merchandise. The public storefront runs on Shopify. The company is backed by a US$300K pre-seed from 500 Global, bringing total capital raised to roughly US$800K.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/branddu.png
layout: provider
modified: '2026-10-06'
name: Branddu
nav: Providers
network: true
overview: 'Branddu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Merchandising, Promotional Products, Procurement, and Merch Tech.


  Branddu''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/branddu/branddu-2026-08-07T162745.png
security:
- kind: domain-security
  name: Branddu Domain Security
  slug: branddu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: branddu
tags:
- Company
- Merchandising
- Promotional Products
- Procurement
- Merch Tech
- E-Commerce
- B2B
- Shopify
- Colombia
website: https://branddu.com
---
