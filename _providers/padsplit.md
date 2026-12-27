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
  href: https://artifacts.apis.io/padsplit/security/padsplit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/padsplit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://padsplit.com/
- group: company
  title: ''
  type: Blog
  url: https://www.padsplit.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.padsplit.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.padsplit.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.padsplit.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.padsplit.com/login
- group: commercial
  href: https://artifacts.apis.io/padsplit/terms/padsplit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/padsplit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/padsplit/privacy/padsplit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/padsplit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/padsplit/eligibility/padsplit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/padsplit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/padsplit/ai-preferences/padsplit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/padsplit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/padsplit/data-license/padsplit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/padsplit-data-license.yml
created: '2026-07-17'
description: PadSplit is an Atlanta-based co-living marketplace that makes affordable housing accessible by connecting members seeking private rooms in shared homes with property owners who host them. The platform offers flexible weekly payments, fast move-ins, all-inclusive rent (utilities, wifi, and furnishings), member background screening, and a rewards program that helps residents build credit. PadSplit operates across multiple U.S. metros as a two-sided marketplace serving both members (renters) and hosts (property owners), and was backed by Techstars. The company has no public developer program, API, or documentation surface at this time; this profile captures its identity and domain-security posture.
image: https://www.padsplit.com/img/PS-link-share-img.jpg
layout: provider
modified: '2026-07-20'
name: PadSplit
nav: Providers
network: true
overview: 'PadSplit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Housing, Marketplace, and Rentals.


  PadSplit''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/padsplit/padsplit-2026-08-07T191254.png
security:
- kind: domain-security
  name: PadSplit Domain Security
  slug: padsplit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: padsplit
tags:
- Company
- Real Estate
- Housing
- Marketplace
- Rentals
- Co-Living
- Affordable Housing
- Property Management
website: https://padsplit.com/
---
