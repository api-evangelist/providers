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
api_count: 1
apis:
- description: inDrive provides ride-hailing, delivery, and urban services but does not publish a public developer API.
  name: inDrive API
  slug: indrive-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/indrive/hosts/indrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/indrive/vendors/indrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indrive-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://indrive.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://indrive.com/newsroom
- group: auth
  href: https://artifacts.apis.io/indrive/security/indrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indrive.com
- group: docs
  title: ''
  type: Documentation
  url: https://indrive.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://indrive.com/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inDriver
- group: company
  title: ''
  type: Blog
  url: https://blog.indrive.com/
- group: operate
  title: ''
  type: Support
  url: https://indrive.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indrive.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indrive.com/legal
coverage:
  checked: '2026-12-12'
  detail: inDrive does not publish a public developer API or specification.
  evidence:
  - status: 0
    url: https://api.indrive.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: inDrive is a global ride-hailing, delivery, and urban-services platform built around a peer-to-peer, name-your-price model in which passengers propose a fare and nearby drivers accept, counter, or decline it directly. Founded in 2012 by Arsen Tomsky in Yakutsk, Russia and now headquartered in Mountain View, California, the company operates across roughly 48 countries and more than 1,000 cities, with over 400 million app downloads. Beyond city rides it offers intercity transport, courier and freight delivery, on-demand task services, and driver lending. inDrive was added to the API Evangelist network as a portfolio company of Bond Capital and General Catalyst. inDrive does not publish a public developer API, OpenAPI specification, SDKs, or a developer portal; its GitHub organization hosts internal engineering frameworks and an engineering handbook rather than external API definitions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/indrive.png
layout: provider
modified: '2026-10-06'
name: Indrive
nav: Providers
network: true
overview: 'Indrive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Ride Hailing, Delivery, and Freight.


  Indrive''s developer surface includes engineering blog, documentation, API reference, support, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/indrive/indrive-2026-10-11T190553.png
security:
- kind: domain-security
  name: Indrive Domain Security
  slug: indrive-domain-security
  summary_line: TLSv1.3 · DMARC
slug: indrive
tags:
- Company
- Mobility
- Ride Hailing
- Delivery
- Freight
- Transportation
- Marketplace
website: https://indrive.com
---
