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
- group: company
  title: ''
  type: Website
  url: http://www.invaluable.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.invaluable.com/inv/apiinfo/
- group: operate
  title: ''
  type: Support
  url: https://www.invaluable.com/inv/help/
- group: company
  title: ''
  type: Blog
  url: https://www.invaluable.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invaluable
- group: commercial
  title: ''
  type: Pricing
  url: https://www.invaluable.com/inv/private-label/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invaluable.com/inv/agreements/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invaluable.com/inv/agreements/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/invaluable/llms/invaluable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invaluable-llms.txt
- group: auth
  href: https://artifacts.apis.io/invaluable/security/invaluable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invaluable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/invaluable/terms/invaluable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/invaluable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/invaluable/privacy/invaluable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/invaluable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/invaluable/eligibility/invaluable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/invaluable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/invaluable/ai-preferences/invaluable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/invaluable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/invaluable/data-license/invaluable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/invaluable-data-license.yml
created: '2026-07-17'
description: Invaluable is the world's leading online marketplace for fine art, antiques and collectibles, founded in 1986. The platform aggregates live and timed auctions from more than 5,000 premier auction houses across 53 countries, giving collectors worldwide a single place to discover, bid on, and win items — with over 260,000 items listed at any time and an archive of 66+ million price records. Invaluable also operates AuctionZip and a Private Label / Connect white-label offering, and provides a partner-only Catalog Upload API that lets auction-management software companies add, edit, and delete lots in timed and live sales directly from their own systems. The company is backed by Insight Partners.
image: https://www.invaluable.com/inv/about-us/wp-content/uploads/sites/64/2020/09/INV-White.png
layout: provider
modified: '2026-07-19'
name: Invaluable
nav: Providers
network: true
overview: 'Invaluable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Auctions, Marketplace, Art, and Antiques.


  Invaluable''s developer surface includes API reference, support, engineering blog, pricing, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.22
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invaluable/invaluable-2026-07-25T222731.png
security:
- kind: domain-security
  name: Invaluable Domain Security
  slug: invaluable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: invaluable
tags:
- Company
- Auctions
- Marketplace
- Art
- Antiques
- Collectibles
- E-Commerce
- Bidding
website: http://www.invaluable.com/
---
