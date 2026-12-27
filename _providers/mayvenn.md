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
  url: https://shop.mayvenn.com/blogs/blog.atom
- group: company
  title: ''
  type: Website
  url: https://shop.mayvenn.com
- group: company
  title: ''
  type: Blog
  url: https://shop.mayvenn.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://shop.mayvenn.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.mayvenn.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.mayvenn.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://shop.mayvenn.com/account/login
- group: auth
  href: https://artifacts.apis.io/mayvenn/security/mayvenn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mayvenn-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mayvenn/terms/mayvenn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mayvenn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mayvenn/privacy/mayvenn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mayvenn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mayvenn/eligibility/mayvenn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mayvenn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mayvenn/ai-preferences/mayvenn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mayvenn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mayvenn/data-license/mayvenn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mayvenn-data-license.yml
created: '2026-07-17'
description: Mayvenn is an Oakland, California beauty-commerce company that sells quality virgin human hair extensions, sew-in weave bundles, closures, frontals, and human hair wigs directly to consumers and through a network of more than 100,000 hair stylists. Founded by Diishan Imira and backed by a16z and 500 Global, Mayvenn pairs its hair products with a stylist-driven distribution model and a 30-day return policy, running its storefront on Shopify at shop.mayvenn.com. The company does not currently publish a public first-party developer API; this profile captures its web identity, security posture, and commercial link surface for the API Evangelist network.
image: https://shop.mayvenn.com/cdn/shop/files/Mayvenn_Logo_-_Black_Background_White_Text_493e2dda-7ccb-448d-a9b5-1695a9efbb5d.jpg?v=1737741893
layout: provider
modified: '2026-10-06'
name: Mayvenn
nav: Providers
network: true
overview: 'Mayvenn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Hair Care, E-Commerce, and Retail.


  Mayvenn''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.8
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
screenshot: https://apis.io/screenshots/mayvenn/mayvenn-2026-08-07T172138.png
security:
- kind: domain-security
  name: Mayvenn Domain Security
  slug: mayvenn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mayvenn
tags:
- Company
- Beauty
- Hair Care
- E-Commerce
- Retail
- Consumer Goods
- Cosmetics
website: https://shop.mayvenn.com
---
