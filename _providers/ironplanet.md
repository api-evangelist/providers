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
  url: https://www.ironplanet.com
- group: company
  title: ''
  type: About
  url: https://www.ironplanet.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.ironplanet.com/contact-us
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ironplanet.com/how-to-buy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ironplanet.com/pop/terms_page.jsp?noh1=yes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rbglobal.com/privacy-statement/
- group: company
  title: ''
  type: Blog
  url: https://blog.rbauction.com
- group: auth
  href: https://artifacts.apis.io/ironplanet/security/ironplanet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironplanet-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ironplanet/well-known/ironplanet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironplanet-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/ironplanet/terms/ironplanet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ironplanet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ironplanet/privacy/ironplanet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ironplanet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ironplanet/eligibility/ironplanet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ironplanet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ironplanet/ai-preferences/ironplanet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ironplanet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ironplanet/data-license/ironplanet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ironplanet-data-license.yml
created: '2026-07-17'
description: IronPlanet is an online marketplace for buying and selling used heavy construction equipment and trucks across categories including construction, trucks, agriculture, mining, forestry, and oil and gas. The platform offers online auctions, buy-now listings, make-an-offer, sealed auctions, and on-site auctions, with detailed third-party inspection reports backed by its IronClad Assurance certification program. IronPlanet operates regional marketplaces for North America, Europe/Middle East, and Asia-Pacific and is part of the Ritchie Bros. (RB Global) family of businesses. This company was surfaced as a portfolio company of accel and kleiner-perkins and added to the API Evangelist network for enrichment; no public developer API surface was found during enrichment.
image: https://www.ironplanet.com/n_images/logo.png
layout: provider
modified: '2026-07-19'
name: IronPlanet
nav: Providers
network: true
overview: 'IronPlanet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Heavy Equipment, and Auctions.


  IronPlanet''s developer surface includes support, getting-started guide, engineering blog, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.1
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
screenshot: https://apis.io/screenshots/ironplanet/ironplanet-2026-07-25T222920.png
security:
- kind: domain-security
  name: IronPlanet Domain Security
  slug: ironplanet-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ironplanet
tags:
- Company
- E-Commerce
- Marketplace
- Heavy Equipment
- Auctions
- Used Equipment
- Construction
- Ritchie Bros
website: https://www.ironplanet.com
---
