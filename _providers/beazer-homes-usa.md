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
artifact_total: 21
common:
- group: company
  title: ''
  type: Website
  url: https://www.beazer.com/
- group: auth
  href: https://artifacts.apis.io/beazer-homes-usa/security/beazer-homes-usa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beazer-homes-usa-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.beazer.com
- group: company
  title: ''
  type: Blog
  url: https://ir.beazer.com/news-releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Beazer-Homes
- group: operate
  title: ''
  type: Contact
  url: https://www.beazer.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beazer.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beazer.com/legal/privacy-policy
created: '2026-05-05'
description: 'Beazer Homes USA, Inc. (NYSE: BZH) is an Atlanta, Georgia-headquartered national homebuilder founded in 1985 and publicly listed since 1994. The company designs, sells, and builds single-family and multi-family homes across approximately thirteen U.S. states under brand differentiators such as Choice Plans (customizable floorplans), Mortgage Choice (competitive lender program), Style Choice (interior personalization), and Livable Features (accessibility options). Beazer markets itself as "America''s #1 Energy-Efficient Homebuilder," citing homes that are 44% more efficient than the average HERS-rated new home and shipping whole-house ERV ventilation in 100% of homes. As of the most recent public data point (FY2016 10-K), Beazer reported revenue of $1.822B, delivered 5,419 homes, operated 161 active communities, and employed approximately 1,100 people. The company has no public developer program or external APIs; its digital surface is a consumer-facing marketing/community-finder
  website plus an investor relations portal.'
features:
- description: Customizable floorplan program letting buyers reconfigure rooms (e.g., add a bedroom, extend the great room) on a fixed plan template before construction.
  name: Choice Plans
- description: Competitive lender program that surfaces multiple mortgage offers so buyers can comparison-shop financing rather than being routed to a single preferred lender.
  name: Mortgage Choice
- description: Design studio program for personalizing interior finishes, fixtures, flooring, and cabinetry.
  name: Style Choice
- description: Accessibility-oriented design options (wider doorways, lever handles, accessible heights) intended to support aging-in-place and multi-generational living.
  name: Livable Features
- description: All Beazer homes are built to a HERS-rated efficiency target marketed as 44% better than the average HERS-rated new home, with whole-house ERV ventilation and enhanced air sealing.
  name: Energy Efficient Construction
- description: Whole-house Energy Recovery Ventilator (ERV) installed in 100% of Beazer homes for continuous fresh-air exchange.
  name: Indoor Air Quality
- description: Exterior wall assemblies up to 50% thicker than standard construction for improved thermal and acoustic performance.
  name: Enhanced Insulation
- description: One-, two-, and ten-year limited warranty coverage on every Beazer-built home.
  name: Warranty Program
image: https://avatars.githubusercontent.com/u/198595107?v=4
integrations:
- description: Beazer communities and quick move-in inventory are syndicated to MLS, Zillow, Realtor.com, and broker portals.
  name: Multiple Listing Service (MLS)
- description: Co-broke program with licensed real-estate agents for buyer representation.
  name: Realtor Partner Program
- description: Network of preferred mortgage lenders that compete on rate and fees for Beazer buyers.
  name: Mortgage Choice Lender Network
- description: Third-party customer-experience measurement program cited by Beazer for its customer-experience ranking.
  name: TrustBuilder Surveys
layout: provider
modified: '2026-05-23'
name: Beazer Homes USA
nav: Providers
network: true
overview: 'Beazer Homes USA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Homebuilder, Real Estate, Construction, Residential, and Energy Efficiency.


  Beazer Homes USA''s developer surface includes developer portal, engineering blog, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 13.2
      score: 3.8
      weight: 0.15
    base: 7.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.35
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beazer-homes-usa/beazer-homes-usa-2026-06-20T173114.png
security:
- kind: domain-security
  name: Beazer Homes USA Domain Security
  slug: beazer-homes-usa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beazer-homes-usa
solutions:
- description: Production plans with structural Choice Plan options.
  name: Choice Plans Homes
- description: Beazer's age-targeted attached-home community concept for downsizing buyers.
  name: Gatherings (Active Adult)
- description: Completed or near-completed homes available for accelerated closing.
  name: Quick Move-In Inventory
tags:
- Homebuilder
- Real Estate
- Construction
- Residential
- Energy Efficiency
- Housing
- Consumer
- Fortune 1000
- NYSE
use_cases:
- description: Consumer buys a new single-family or attached home in an active Beazer community, with selectable plan and finishes.
  name: New Construction Home Purchase
- description: Entry-level price-band communities marketed with affordability, warranty, and mortgage-shopping support.
  name: First-Time Homebuyer
- description: Larger Choice Plans and upgraded Style Choice packages targeted at families upgrading from a starter home.
  name: Move-Up Buyer
- description: Livable Features and single-story plans positioned at empty- nester and active-adult buyers.
  name: Active Adult / Age-Targeted
- description: Buyer selects a plan, Choice Plan structural option, and Style Choice finishes during the pre-construction period.
  name: Build-to-Order Personalization
website: https://www.beazer.com/
---
