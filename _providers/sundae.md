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
  url: https://sundae.com
- group: company
  title: ''
  type: Blog
  url: https://sundae.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sundae.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sundae.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/sundae/security/sundae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sundae-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sundae/terms/sundae-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sundae-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sundae/privacy/sundae-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sundae-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sundae/eligibility/sundae-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sundae-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sundae/ai-preferences/sundae-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sundae-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sundae/data-license/sundae-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sundae-data-license.yml
created: '2026-07-17'
description: Sundae is a residential real estate marketplace that buys homes directly from homeowners for cash and resells them to a vetted network of property investors. Sellers get a competitive as-is cash offer with no repairs, showings, or fees, flexible closings in as little as 10 days, and an optional cash advance before closing; investors access off-market and distressed properties through the Sundae Marketplace. Backed by QED Investors, Sundae operates a consumer-facing website, an investor marketplace, and an agent referral program. It is a proptech/fintech company and, as of this enrichment pass, publishes no public developer API, documentation, or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sundae.png
layout: provider
modified: '2026-07-21'
name: Sundae
nav: Providers
network: true
overview: 'Sundae is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Real Estate, PropTech, and Marketplace.


  Sundae''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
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
screenshot: https://apis.io/screenshots/sundae/sundae-2026-09-02T161132.png
security:
- kind: domain-security
  name: Sundae Domain Security
  slug: sundae-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: sundae
tags:
- Company
- Fintech
- Real Estate
- PropTech
- Marketplace
- Home Buying
- Investor
website: https://sundae.com
---
