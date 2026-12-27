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
- group: other
  title: Unilever
  type: ParentCompany
  url: https://apis.io/providers/unilever/
- group: auth
  href: https://artifacts.apis.io/dollar-shave/security/dollar-shave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dollar-shave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://us.dollarshaveclub.com/
- group: company
  title: ''
  type: Blog
  url: https://us.dollarshaveclub.com/blogs/club-chronicles
- group: operate
  title: ''
  type: HelpCenter
  url: https://ask.dollarshaveclub.com/
- group: operate
  title: ''
  type: Support
  url: https://ask.dollarshaveclub.com/en-US/how-do-i-contact-you-192340
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ask.dollarshaveclub.com/en-US/privacy-policy-195939
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ask.dollarshaveclub.com/en-US/terms-of-service-195938
- group: start
  title: ''
  type: Login
  url: https://us.dollarshaveclub.com/account/login
- group: agent
  href: https://artifacts.apis.io/dollar-shave/well-known/dollar-shave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dollar-shave-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.dollarshaveclub.com
- group: commercial
  href: https://artifacts.apis.io/dollar-shave/terms/dollar-shave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dollar-shave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dollar-shave/privacy/dollar-shave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dollar-shave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dollar-shave/eligibility/dollar-shave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dollar-shave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dollar-shave/ai-preferences/dollar-shave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dollar-shave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dollar-shave/data-license/dollar-shave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dollar-shave-data-license.yml
created: '2026-07-17'
description: Dollar Shave Club is a direct-to-consumer men's grooming and personal-care brand founded in 2011 and acquired by Unilever in 2016, best known for pioneering the subscription razor model that ships blades, shave butter, skincare and body-care products to members on a recurring schedule. The company sells through its own e-commerce storefront (dollarshaveclub.com, built on Shopify) as well as retail channels, offering razor handles and cartridges, grooming kits and gift sets. It surfaces in the API Evangelist network as a portfolio company of Battery Ventures. Dollar Shave Club does not operate a public developer program or documented API; its digital surface is a consumer Shopify storefront whose only machine-discoverable interface is Shopify's customer-account OAuth/OIDC (including a customer-account MCP API scope) exposed at the store's /.well-known/ discovery endpoints.
image: http://us.dollarshaveclub.com/cdn/shop/files/tomsbanner_ecd930c7-64fc-424c-90e6-ceed4920c87f.png?v=1746549885
layout: provider
modified: '2026-07-18'
name: Dollar Shave
nav: Providers
network: true
overview: 'Dollar Shave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Retail, and Subscription.


  Dollar Shave''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.81
  coverage:
    artifact_dirs: 12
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
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dollar-shave/dollar-shave-2026-08-07T164509.png
security:
- kind: domain-security
  name: Dollar Shave Domain Security
  slug: dollar-shave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dollar-shave
tags:
- Company
- Consumer
- E-Commerce
- Retail
- Subscription
- Grooming
- Personal Care
- Direct to Consumer
- Shopify
website: https://us.dollarshaveclub.com/
---
