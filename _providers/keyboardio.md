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
- group: company
  title: ''
  type: Website
  url: https://keyboard.io/
- group: operate
  title: ''
  type: Support
  url: https://shop.keyboard.io/pages/support
- group: company
  title: ''
  type: Blog
  url: https://shop.keyboard.io/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keyboardio
- group: start
  title: ''
  type: SignUp
  url: https://account.keyboard.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.keyboard.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.keyboard.io/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop.keyboard.io/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/keyboardio/well-known/keyboardio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keyboardio-well-known.yml
- group: other
  href: https://artifacts.apis.io/keyboardio/well-known/keyboardio-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/keyboardio-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/keyboardio/authentication/keyboardio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keyboardio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keyboardio/scopes/keyboardio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/keyboardio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/keyboardio/security/keyboardio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyboardio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/keyboardio/terms/keyboardio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keyboardio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keyboardio/privacy/keyboardio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keyboardio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keyboardio/eligibility/keyboardio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keyboardio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/keyboardio/ai-preferences/keyboardio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/keyboardio-ai-preferences.yml
created: '2026-07-17'
description: Keyboardio is a hardware company that designs and sells premium ergonomic mechanical keyboards, including the sculpted hardwood Model 100, the ultra- portable Atreus, and the upcoming Preonic. Its keyboards run fully open-source, reprogrammable firmware (Kaleidoscope) configured through the cross-platform Chrysalis GUI, both developed in the open on GitHub. Keyboardio sells direct through a Shopify storefront at shop.keyboard.io; customer login and account management use Shopify Customer Accounts (OpenID Connect / OAuth 2.0) bound to the keyboard.io domain. Keyboardio has no first-party public HTTP API — this profile captures the real developer, open-source, and identity surfaces the company publishes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keyboardio.png
layout: provider
modified: '2026-07-19'
name: Keyboardio
nav: Providers
network: true
overview: 'Keyboardio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mechanical Keyboards, Hardware, Ergonomics, and Open Source.


  Keyboardio''s developer surface includes support, engineering blog, signup flow, pricing, authentication, and 12 more developer resources.'
random_paper: 25
scopes:
- name: Keyboardio Scopes
  scope_count: 4
  slug: keyboardio-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.1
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
screenshot: https://apis.io/screenshots/keyboardio/keyboardio-2026-08-07T171131.png
security:
- kind: authentication
  name: Keyboardio Authentication
  slug: keyboardio-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Keyboardio Domain Security
  slug: keyboardio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keyboardio
tags:
- Company
- Mechanical Keyboards
- Hardware
- Ergonomics
- Open Source
- Firmware
- Keyboards
- E-Commerce
website: https://keyboard.io/
---
