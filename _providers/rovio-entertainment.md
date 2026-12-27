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
  type: BlogRSS
  url: https://www.rovio.com/articles/feed/
- group: auth
  href: https://artifacts.apis.io/rovio-entertainment/security/rovio-entertainment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rovio-entertainment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rovio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rovio.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rovio.com/terms-of-service/
- group: company
  title: ''
  type: Blog
  url: https://www.rovio.com/news/
- group: company
  title: ''
  type: Website
  url: http://www.rovio.com
- group: commercial
  href: https://artifacts.apis.io/rovio-entertainment/terms/rovio-entertainment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rovio-entertainment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rovio-entertainment/privacy/rovio-entertainment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rovio-entertainment-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rovio-entertainment/eligibility/rovio-entertainment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rovio-entertainment-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rovio-entertainment/ai-preferences/rovio-entertainment-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rovio-entertainment-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rovio-entertainment/data-license/rovio-entertainment-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rovio-entertainment-data-license.yml
created: '2026-07-17'
description: Rovio Entertainment is a Finnish mobile game company founded in 2003 and headquartered in Espoo, best known for the Angry Birds franchise and a portfolio of casual and puzzle titles played by hundreds of millions of players worldwide. It operates game studios across Finland, Sweden, Denmark, Canada, Spain, and Turkey, and became part of Sega Sammy Holdings in 2023. Rovio was surfaced as a portfolio company of Atomico and added to the API Evangelist network. As of this enrichment pass Rovio publishes a corporate/marketing website but no public developer portal, API, SDK, or well-known discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rovio-entertainment.png
layout: provider
modified: '2026-10-06'
name: Rovio Entertainment
nav: Providers
network: true
overview: 'Rovio Entertainment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Games, Entertainment, and Games.


  Rovio Entertainment''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rovio-entertainment/rovio-entertainment-2026-09-02T154142.png
security:
- kind: domain-security
  name: Rovio Entertainment Domain Security
  slug: rovio-entertainment-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rovio-entertainment
tags:
- Company
- Gaming
- Mobile Games
- Entertainment
- Games
- Finland
- Angry Birds
website: https://www.rovio.com
---
