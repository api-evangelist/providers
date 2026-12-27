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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.fetch.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fetch.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fetch.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://help.fetch.com/hc/en-us
- group: company
  title: ''
  type: Careers
  url: https://www.fetch.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fetch.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fetch.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fetch-rewards
- group: auth
  href: https://artifacts.apis.io/fetch/well-known/fetch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fetch-security.txt
- group: agent
  href: https://artifacts.apis.io/fetch/well-known/fetch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fetch/security/fetch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fetch-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/fetchrewards_vdp
- group: auth
  href: https://artifacts.apis.io/fetch/security/fetch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetch.com/
- group: company
  title: ''
  type: Blog
  url: https://fetch.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://fetch.com/
- group: commercial
  href: https://artifacts.apis.io/fetch/terms/fetch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fetch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fetch/privacy/fetch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fetch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fetch/eligibility/fetch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fetch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fetch/ai-preferences/fetch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fetch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fetch/data-license/fetch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fetch-data-license.yml
created: '2026-07-17'
description: Fetch (formerly Fetch Rewards) is a consumer rewards and loyalty platform that lets shoppers earn points by scanning receipts and shopping at more than 600 partner brands in-store and online, playing mobile games, and redeeming offers, then exchange those points for gift cards to retailers such as Amazon, Target, and Uber. Its Fetch for Business arm turns verified purchase data into full-funnel brand engagement, consumer spending insights, and campaign tooling (including the Fetch Ad Manager) for CPG, retail, restaurant, and agency partners. Fetch is a private, venture-backed company; it operates a consumer mobile app plus a Chrome extension and does not publish a public developer API.
image: https://fetch.com/assets/images/share-images/fetch-com-share-image.jpg
layout: provider
modified: '2026-07-19'
name: Fetch
nav: Providers
network: true
overview: 'Fetch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Rewards, Loyalty, and Shopping.


  Fetch''s developer surface includes engineering blog, support, documentation, and 18 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fetch/fetch-2026-07-25T214351.png
security:
- kind: domain-security
  name: Fetch Domain Security
  slug: fetch-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fetch Vulnerability Disclosure
  slug: fetch-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: fetch
tags:
- Company
- Consumer
- Rewards
- Loyalty
- Shopping
- Receipts
- Mobile App
- Advertising
- Consumer Packaged Goods
- Consumer Rewards
- Retail
- Fintech
website: https://www.fetch.com/
---
