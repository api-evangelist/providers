---
access_model:
  confidence: high
  label: No published developer access
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
  href: https://artifacts.apis.io/douglas-elliman/security/douglas-elliman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/douglas-elliman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elliman.com/
- group: company
  title: ''
  type: About
  url: https://www.elliman.com/about-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.elliman.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elliman.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elliman.com/privacy-policy
- group: other
  title: ''
  type: SiteMap
  url: https://www.elliman.com/site-map
- group: company
  title: ''
  type: Press
  url: https://www.elliman.com/press-news
- group: company
  title: ''
  type: Careers
  url: https://www.elliman.com/careers
- group: other
  title: ''
  type: Research
  url: https://www.elliman.com/corporate-resources/market-reports
- group: other
  title: ''
  type: Research
  url: https://www.elliman.com/corporate-resources/research-reports
- group: docs
  title: ''
  type: Guides
  url: https://www.elliman.com/sellers-buyers-renters-guides
- group: company
  title: ''
  type: Blog
  url: https://www.elliman.com/insider
- group: operate
  title: ''
  type: Contact
  url: https://www.elliman.com/offices
- group: design
  href: https://artifacts.apis.io/douglas-elliman/conformance/douglas-elliman-conformance.yml
  title: ''
  type: Conformance
  url: conformance/douglas-elliman-conformance.yml
- group: design
  href: https://artifacts.apis.io/douglas-elliman/lifecycle/douglas-elliman-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/douglas-elliman-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/douglas-elliman/llms/douglas-elliman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/douglas-elliman-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DouglasElliman
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/douglaselliman/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/DouglasElliman
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/douglaselliman/
- group: commercial
  href: https://artifacts.apis.io/douglas-elliman/terms/douglas-elliman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/douglas-elliman-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/douglas-elliman/privacy/douglas-elliman-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/douglas-elliman-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/douglas-elliman/eligibility/douglas-elliman-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/douglas-elliman-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/douglas-elliman/ai-preferences/douglas-elliman-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/douglas-elliman-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/douglas-elliman/data-license/douglas-elliman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/douglas-elliman-data-license.yml
created: '2026-07-26'
description: 'Douglas Elliman Inc. (NYSE: DOUG) is a residential real estate brokerage founded in 1911 and headquartered at 575 Madison Avenue, New York City. It is one of the largest brokerages in the New York metropolitan area and among the largest in the United States, with roughly 6,000 agents across New York, Florida, California, Texas, Colorado, Massachusetts, Connecticut, Nevada, New Jersey, Vermont, the Mid-Atlantic, and international outposts in France and Monaco. Its home market is the United States. In the value chain Douglas Elliman sits on the SELL side as a licensed brokerage and MLS participant — it consumes MLS listing data under IDX and broker agreements rather than originating a syndicated feed — and it extends into development marketing, property management, commercial brokerage, title and escrow (Douglas Elliman Title), relocation, and PropTech venture investment through New Valley Ventures. Its API posture is honest and thin: no developer portal, no published API documentation,
  no OpenAPI or OData $metadata contract, and no published access path of any kind. developer.elliman.com, developers.elliman.com, and docs.elliman.com all resolve to the marketing homepage via a wildcard catch-all rather than to a portal, and api.elliman.com exists as an IIS/ASP.NET host that returns HTTP 403 at its root with no documentation behind it. On RESO, Douglas Elliman Real Estate is listed as a Class D member (Brokers, Agents and Appraisers) on the RESO membership roster but does NOT appear in the RESO certified-organizations directory — it is a RESO member, not a RESO-certified data provider, and it publishes no Web API or Data Dictionary certification, no OData endpoint, and no UPI surface. The single public engineering artifact the company ships is a GitHub fork of a third-party .NET RETS client library, which is consumer-side evidence that Elliman pulls MLS data in rather than producer-side evidence that it exposes any.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/douglas-elliman.png
layout: provider
modified: '2026-07-26'
name: Douglas Elliman
nav: Providers
network: true
overview: 'Douglas Elliman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United States, Brokerage, Property Listings, and MLS.


  Douglas Elliman''s developer surface includes engineering blog and 25 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 20.6
      score: 19.8
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/douglas-elliman/douglas-elliman-2026-08-07T164508.png
security:
- kind: domain-security
  name: Douglas Elliman Domain Security
  slug: douglas-elliman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: douglas-elliman
tags:
- Real Estate
- United States
- Brokerage
- Property Listings
- MLS
- IDX
- RESO
- Rentals
- Commercial Real Estate
- Property Management
- Title
- Escrow
- PropTech
- Luxury Real Estate
- New Development
website: https://www.elliman.com/
---
