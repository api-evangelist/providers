---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/we11done/security/we11done-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/we11done-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.we11-done.com/
- group: operate
  title: ''
  type: Support
  url: https://www.we11-done.com/us/service/faq.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.we11-done.com/us/service/agreement.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.we11-done.com/us/service/private_new.php
- group: start
  title: ''
  type: SignUp
  url: https://www.we11-done.com/us/member/join.php
- group: start
  title: ''
  type: Login
  url: https://www.we11-done.com/us/member/login.php
- group: commercial
  href: https://artifacts.apis.io/we11done/terms/we11done-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/we11done-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/we11done/privacy/we11done-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/we11done-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/we11done/eligibility/we11done-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/we11done-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/we11done/data-license/we11done-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/we11done-data-license.yml
created: '2026-07-17'
description: 'WE11DONE (pronounced "well done") is a Seoul-based fashion label founded in 2015 by Dami Kwon and Jessica Jung, the duo behind the Seoul concept boutique Rare Market. The brand fuses late-1990s and early-2000s streetwear and athleisure aesthetics into a globally distributed designer ready-to-wear line, sold through its own e-commerce storefront at we11-done.com and stockists worldwide. Surfaced as a consumer-sector portfolio company of HSG and added to the API Evangelist network as a lead. An enrichment pass on 2026-07-21 confirmed the company operates a direct-to-consumer retail website but publishes no developer API surface: no developer portal, API reference, well-known metadata, or llms.txt were found.'
image: https://gdadmin.we11-done.com/data/common/snsRepresentImage.jpg?v=1748500116
layout: provider
modified: '2026-07-21'
name: WE11DONE
nav: Providers
network: true
overview: 'WE11DONE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Retail, and E-Commerce.


  WE11DONE''s developer surface includes support, signup flow, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/we11done/we11done-2026-09-02T170522.png
security:
- kind: domain-security
  name: WE11DONE Domain Security
  slug: we11done-domain-security
  summary_line: TLSv1.3
slug: we11done
tags:
- Company
- Consumer
- Fashion
- Retail
- E-Commerce
- Streetwear
- Apparel
- South Korea
website: https://www.we11-done.com/
---
