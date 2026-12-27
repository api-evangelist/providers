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
- group: other
  href: https://artifacts.apis.io/mistplay/hosts/mistplay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mistplay-hosts.yml
- group: other
  href: https://artifacts.apis.io/mistplay/vendors/mistplay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mistplay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mistplay.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mistplay.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mistplay
- group: auth
  href: https://artifacts.apis.io/mistplay/security/mistplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mistplay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mistplay.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mistplay.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.mistplay.com/hc/en-us
- group: other
  title: ''
  type: Business
  url: https://business.mistplay.com/
- group: commercial
  href: https://artifacts.apis.io/mistplay/terms/mistplay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mistplay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mistplay/privacy/mistplay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mistplay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mistplay/eligibility/mistplay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mistplay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mistplay/ai-preferences/mistplay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mistplay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mistplay/data-license/mistplay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mistplay-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Provider's website renders documentation via JavaScript, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://www.mistplay.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: Mistplay is a mobile gaming platform that lets users earn real money and gift cards by playing free games. Players accumulate points for time spent gaming, which can be redeemed for popular gift cards from Amazon, Visa, Starbucks, and more. The service targets casual gamers looking to monetize their playtime while offering a curated selection of games and a rewards marketplace.
image: https://assets.mistplay.com/assets/tp/images/og-mistplay-new.png
layout: provider
modified: '2026-10-28'
name: Mistplay
nav: Providers
network: true
overview: 'Mistplay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Rewards, Mobile, Gift Cards, and Company.


  Mistplay''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/mistplay/mistplay-2026-11-03T135702.png
security:
- kind: domain-security
  name: Mistplay Domain Security
  slug: mistplay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mistplay
tags:
- Gaming
- Rewards
- Mobile
- Gift Cards
- Company
website: https://www.mistplay.com/
---
