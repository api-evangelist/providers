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
  url: https://flyfin.tax/
- group: company
  title: ''
  type: Blog
  url: https://flyfin.tax/blog
- group: operate
  title: ''
  type: Support
  url: https://flyfin.tax/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyfin.tax/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flyfin.tax/terms-of-service
- group: company
  title: ''
  type: Partners
  url: https://flyfin.tax/partner-with-us
- group: auth
  href: https://artifacts.apis.io/flyfin/security/flyfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyfin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/flyfin/terms/flyfin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flyfin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flyfin/privacy/flyfin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flyfin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flyfin/eligibility/flyfin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flyfin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flyfin/data-license/flyfin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flyfin-data-license.yml
created: '2026-07-17'
description: FlyFin is an AI-powered tax preparation and filing platform for freelancers, self-employed individuals, 1099 contractors, sole proprietorships, LLCs, S-Corps, C-Corps, partnerships, and W-2 employees. It pairs an A.I. deduction scanner that connects to 2,000+ financial institutions through Plaid with a team of certified CPAs who prepare and file federal and state returns. The product suite includes a quarterly tax calculator, a CPA-certified AI tax assistant for unlimited questions, audit insurance with IRS representation, and Excel tax-summary exports. FlyFin operates as a consumer mobile and web application (iOS and Android) and does not publish a public developer API. It was surfaced as a portfolio company of Accel and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flyfin.png
layout: provider
modified: '2026-07-19'
name: FlyFin
nav: Providers
network: true
overview: 'FlyFin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Tax, Fintech, and Artificial Intelligence.


  FlyFin''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flyfin/flyfin-2026-07-25T214854.png
security:
- kind: domain-security
  name: FlyFin Domain Security
  slug: flyfin-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flyfin
tags:
- Company
- Consumer
- Tax
- Fintech
- Artificial Intelligence
- Accounting
- Freelance
- Self-Employed
website: https://flyfin.tax/
---
