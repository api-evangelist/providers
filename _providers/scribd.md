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
- group: auth
  href: https://artifacts.apis.io/scribd/security/scribd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scribd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scribd.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.scribd.com/developers/platform/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.scribd.com/developers/platform/api
- group: operate
  title: ''
  type: Support
  url: https://support.scribd.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://blog.scribd.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scribd
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scribd.com/subscribe
- group: start
  title: ''
  type: Login
  url: https://www.scribd.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scribd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scribd.com/privacy
- group: build
  href: https://artifacts.apis.io/scribd/packages/scribd-packages.yml
  title: ''
  type: Packages
  url: packages/scribd-packages.yml
- group: build
  href: https://artifacts.apis.io/scribd/packages/scribd-packages.yml
  title: ''
  type: SDKs
  url: packages/scribd-packages.yml
- group: commercial
  href: https://artifacts.apis.io/scribd/terms/scribd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scribd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scribd/privacy/scribd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scribd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scribd/eligibility/scribd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scribd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scribd/ai-preferences/scribd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scribd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scribd/data-license/scribd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scribd-data-license.yml
created: '2026-07-17'
description: 'Scribd Inc. is an American digital-content media company founded in 2007 by Trip Adler, Jared Friedman and Tikhon Bernstam and headquartered in San Francisco, California. It operates four consumer platforms: Scribd (a document-sharing library), Everand (a subscription service for ebooks, audiobooks, magazines, podcasts and sheet music, formerly the flagship Scribd subscription), SlideShare (presentation hosting) and Fable (a social reading app). Scribd was an early Y Combinator company. Its historical public "Platform" API for uploading, converting and displaying documents is now legacy — the official Ruby client (scribd/rscribd) was archived in 2019, Scribd no longer accepts new API accounts, and the SlideShare developer portal has been retired — so this profile documents the company''s identity and the remaining first-party developer artifacts rather than a live API surface.'
image: https://logo.clearbit.com/scribd.com
layout: provider
modified: '2026-07-21'
name: Scribd
nav: Providers
network: true
overview: 'Scribd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documents, Ebooks, Audiobooks, and Publishing.


  Scribd''s developer surface includes documentation, support, engineering blog, pricing, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scribd/scribd-2026-09-02T154615.png
security:
- kind: domain-security
  name: Scribd Domain Security
  slug: scribd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scribd
tags:
- Company
- Documents
- Ebooks
- Audiobooks
- Publishing
- Content
- Subscription
- Media
- Reading
website: https://www.scribd.com
---
