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
api_count: 1
apis:
- description: OAuth 2.0 / OpenID Connect customer-account surface exposed on the soundboks.com store domain by the Shopify Customer Accounts platform. Discovered via the standard /.well-known/openid-configuration a
  name: Soundboks Customer Account API (Shopify)
  slug: soundboks-customer-account-api-shopify
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://soundboks.com/blogs/in-tune
- group: company
  title: ''
  type: BlogRSS
  url: https://soundboks.com/blogs/in-tune.atom
- group: company
  title: ''
  type: Website
  url: https://soundboks.com
- group: operate
  title: ''
  type: Support
  url: https://soundboks.com/pages/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundboks.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundboks.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/soundboks/well-known/soundboks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soundboks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/soundboks/authentication/soundboks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundboks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soundboks/scopes/soundboks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/soundboks-scopes.yml
- group: auth
  href: https://artifacts.apis.io/soundboks/security/soundboks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundboks-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/soundboks/terms/soundboks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soundboks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soundboks/privacy/soundboks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soundboks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soundboks/eligibility/soundboks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soundboks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/soundboks/ai-preferences/soundboks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/soundboks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/soundboks/data-license/soundboks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soundboks-data-license.yml
created: '2026-07-17'
description: Soundboks is a Danish consumer-electronics company that designs and manufactures loud, durable, battery-powered Bluetooth party speakers (Soundboks 4, Soundboks Mix) plus companion products such as Lightboks party lights. Products are sold direct-to-consumer through a Shopify-powered storefront and controlled with a companion iOS/Android app that supports wireless playback and multi-speaker pairing (TeamUp). Soundboks does not publish a first-party developer API or SDK; its only programmatic surface is the Shopify Customer Account API (OAuth 2.0 / OpenID Connect) exposed on its own store domain via the standard Shopify discovery documents, which is what this enrichment pass captured.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundboks.png
layout: provider
modified: '2026-10-06'
name: Soundboks
nav: Providers
network: true
overview: 'Soundboks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Audio, Bluetooth Speakers, and Hardware.


  Soundboks'' developer surface includes engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 24
scopes:
- name: Soundboks Scopes
  scope_count: 4
  slug: soundboks-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 17.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.82
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.8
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
screenshot: https://apis.io/screenshots/soundboks/soundboks-2026-09-02T160248.png
security:
- kind: authentication
  name: Soundboks Authentication
  slug: soundboks-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Soundboks Domain Security
  slug: soundboks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soundboks
tags:
- Company
- Consumer Electronics
- Audio
- Bluetooth Speakers
- Hardware
- E-Commerce
- Shopify
- Direct to Consumer
website: https://soundboks.com
---
