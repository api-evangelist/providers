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
  href: https://artifacts.apis.io/jinx/security/jinx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jinx-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.thinkjinx.com/blogs/inside-the-bowl-1
- group: company
  title: ''
  type: BlogRSS
  url: https://www.thinkjinx.com/blogs/inside-the-bowl-1.atom
- group: company
  title: ''
  type: Website
  url: https://thinkjinx.com/
- group: company
  title: ''
  type: Blog
  url: https://thinkjinx.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://thinkjinx.com/pages/faq
- group: operate
  title: ''
  type: HelpCenter
  url: https://thinkjinx.com/pages/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinkjinx.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thinkjinx.com/pages/terms
- group: agent
  href: https://artifacts.apis.io/jinx/well-known/jinx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jinx-well-known.yml
- group: auth
  href: https://artifacts.apis.io/jinx/authentication/jinx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jinx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jinx/scopes/jinx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jinx-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/jinx/terms/jinx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jinx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jinx/privacy/jinx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jinx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jinx/eligibility/jinx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jinx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jinx/ai-preferences/jinx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jinx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jinx/data-license/jinx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jinx-data-license.yml
created: '2026-07-17'
description: Jinx is a direct-to-consumer pet nutrition brand selling premium dog and cat food, toppers, and treats at thinkjinx.com. Its product lines span dry kibble, wet food (pate, stews, homestyle), fresh refrigerated meals, jerky and training treats, and meal toppers, formulated with high-quality proteins, probiotics, and superfoods. Backed by Initialized Capital, Jinx sells online and through retail partners. The storefront runs on Shopify; it exposes no first-party public developer API, but the store's Shopify Customer Account API OIDC/OAuth discovery is served live from the domain and is captured in this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jinx.png
layout: provider
modified: '2026-10-06'
name: Jinx
nav: Providers
network: true
overview: 'Jinx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Pet Food, Pet Nutrition, and E-Commerce.


  Jinx''s developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 1
scopes:
- name: Jinx Scopes
  scope_count: 4
  slug: jinx-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jinx/jinx-2026-08-07T171019.png
security:
- kind: authentication
  name: Jinx Authentication
  slug: jinx-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Jinx Domain Security
  slug: jinx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jinx
tags:
- Company
- Consumer
- Pet Food
- Pet Nutrition
- E-Commerce
- Direct to Consumer
- Dogs
- Cats
- Shopify
website: https://thinkjinx.com/
---
