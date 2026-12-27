---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/daily-harvest/security/daily-harvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daily-harvest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daily-harvest.com/
- group: operate
  title: ''
  type: Support
  url: https://daily-harvest.com/blogs/faq
- group: company
  title: ''
  type: Blog
  url: https://daily-harvest.com/blogs/all
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daily-harvest.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daily-harvest.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://account.daily-harvest.com/
- group: agent
  href: https://artifacts.apis.io/daily-harvest/well-known/daily-harvest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daily-harvest-well-known.yml
- group: auth
  href: https://artifacts.apis.io/daily-harvest/authentication/daily-harvest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daily-harvest-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daily-harvest/scopes/daily-harvest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daily-harvest-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/daily-harvest/terms/daily-harvest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daily-harvest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daily-harvest/privacy/daily-harvest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daily-harvest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daily-harvest/eligibility/daily-harvest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daily-harvest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/daily-harvest/ai-preferences/daily-harvest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/daily-harvest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/daily-harvest/data-license/daily-harvest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daily-harvest-data-license.yml
created: '2026-07-17'
description: Daily Harvest is a direct-to-consumer health food delivery company. It sells organic, ready-to-prepare frozen foods — smoothies, oat bowls, elixirs, protein, and boosters — that customers order on daily-harvest.com (a Shopify storefront) and receive shipped frozen to their door, with no subscription required. Daily Harvest is a portfolio company of Lightspeed Venture Partners. It publishes no first-party developer API; its only public programmatic surface is the Shopify Customer Account API OIDC/OAuth2 authorization layer exposed at account.daily-harvest.com.
image: https://daily-harvest.com/cdn/shop/files/DH_logo.jpg?v=1760391224
layout: provider
modified: '2026-07-18'
name: Daily Harvest
nav: Providers
network: true
overview: 'Daily Harvest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Direct to Consumer, E-Commerce, and Food Delivery.


  Daily Harvest''s developer surface includes support, engineering blog, authentication, and 12 more developer resources.'
random_paper: 21
scopes:
- name: Daily Harvest Scopes
  scope_count: 4
  slug: daily-harvest-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.06
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daily-harvest/daily-harvest-2026-08-07T164023.png
security:
- kind: authentication
  name: Daily Harvest Authentication
  slug: daily-harvest-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Daily Harvest Domain Security
  slug: daily-harvest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daily-harvest
tags:
- Company
- Food and Beverage
- Direct to Consumer
- E-Commerce
- Food Delivery
- Health and Wellness
- Subscription
- Shopify
website: https://daily-harvest.com/
---
