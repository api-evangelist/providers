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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.sanlo.io
- group: operate
  title: ''
  type: Support
  url: https://www.sanlo.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.sanlo.io/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sanlo.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sanlo.io/privacy-policy
- group: build
  href: https://artifacts.apis.io/sanlo/packages/sanlo-packages.yml
  title: ''
  type: Packages
  url: packages/sanlo-packages.yml
- group: build
  href: https://artifacts.apis.io/sanlo/packages/sanlo-packages.yml
  title: ''
  type: SDKs
  url: packages/sanlo-packages.yml
- group: design
  href: https://artifacts.apis.io/sanlo/components/sanlo-components.yml
  title: ''
  type: Components
  url: components/sanlo-components.yml
- group: auth
  href: https://artifacts.apis.io/sanlo/security/sanlo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanlo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sanlo/terms/sanlo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sanlo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sanlo/privacy/sanlo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sanlo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sanlo/eligibility/sanlo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sanlo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sanlo/ai-preferences/sanlo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sanlo-ai-preferences.yml
created: '2026-07-17'
description: 'Sanlo is a multi-platform payments and monetization platform built specifically for game developers and studios. Its products let studios run live ops and accept payments outside the walled gardens of the major app stores to reduce platform commission fees: Webshop Builder (a full-stack direct-to-consumer web shop), Web Checkout (accept payments on any website, web shop, or web game), and Unity Checkout (native iOS/Android in-game checkout for Unity titles via a first-party SDK and API, with one-click checkout, fully customizable UI, and creator-code support). Card and payment collection is powered by Adyen underneath. Sanlo also offers game funding to help studios finance user acquisition and growth. The company is backed by Index Ventures and other gaming-focused investors.'
image: https://framerusercontent.com/assets/xZkZn8UGtHjCO3Xfj0sEn6hVyi0.png
layout: provider
modified: '2026-07-21'
name: Sanlo
nav: Providers
network: true
overview: 'Sanlo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Gaming, Payments, and Monetization.


  Sanlo''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sanlo/sanlo-2026-09-02T154355.png
security:
- kind: domain-security
  name: Sanlo Domain Security
  slug: sanlo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sanlo
tags:
- Company
- Entertainment
- Gaming
- Payments
- Monetization
- Checkout
- Fintech
- Games
- SDK
- Web Checkout
website: https://www.sanlo.io
---
