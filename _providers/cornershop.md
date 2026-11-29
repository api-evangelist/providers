---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cornershop/security/cornershop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cornershop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cornershopapp.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.uber.com
- group: other
  title: ''
  type: UberEatsGrocery
  url: https://www.uber.com/us/en/grocery/
- group: company
  title: ''
  type: UberNewsroom
  url: https://www.uber.com/newsroom/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cornershop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cornershop-by-uber/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/cornershop
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Cornershop_(app)
created: '2026-05-24'
description: 'Cornershop is an on-demand grocery and essentials delivery service founded in 2015 in Chile by Oskar Hjertonsson, Daniel Undurraga, and Juan Pablo Cuevas, simultaneously launching in Santiago, Chile and Mexico City, Mexico. The platform connects consumers with personal shoppers who pick and deliver groceries, pharmacy items, and other goods from local supermarkets, specialty stores, and big-box retailers. After a 2018 acquisition attempt by Walmart was blocked by Mexican regulators, Uber agreed in October 2019 to acquire majority ownership, completing full acquisition in July 2021 at a reported valuation north of US$3 billion — Chile''s first unicorn exit. At its peak Cornershop operated in eight countries across the Americas: Chile, Mexico, Brazil, Colombia, Costa Rica, Peru, Canada, and the United States. Beginning in 2021 Uber merged the Cornershop brand into Uber Eats, migrating the grocery vertical ("Uber Eats Grocery") into its main consumer app and progressively shutting
  down the standalone Cornershop apps and websites. As of 2026 cornershopapp.com and cornershop.io redirect to ubereats.com, the Cornershop LLC GitHub organization (archived October 2024) has zero public repositories, and there is no public developer API, SDK, partner program, or technical documentation under the Cornershop brand — Cornershop survives only as engineering history and as the LatAm backbone of Uber Eats Grocery. Community-built unofficial Python wrappers exist on GitHub but reverse-engineer the consumer mobile app and are not sanctioned by Uber.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cornershop.png
layout: provider
modified: '2026-05-24'
name: Cornershop by Uber
nav: Providers
network: true
overview: Cornershop by Uber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery Delivery, On-Demand Delivery, Last Mile Delivery, Consumer App, and E-Commerce.
random_paper: 25
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cornershop/cornershop-2026-06-20T175034.png
security:
- kind: domain-security
  name: Cornershop by Uber Domain Security
  slug: cornershop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cornershop
tags:
- Grocery Delivery
- On-Demand Delivery
- Last Mile Delivery
- Consumer App
- E-Commerce
- Marketplace
- Logistics
- Latin America
- Chile
- Mexico
- Uber
- Uber Eats
- Acquired
- Retail
website: https://cornershopapp.com/
---
