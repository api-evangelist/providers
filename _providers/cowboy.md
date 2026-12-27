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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://cowboy.com
- group: operate
  title: ''
  type: Support
  url: https://cowboy.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://cowboy.com/blogs/stories
- group: start
  title: ''
  type: Login
  url: https://cowboy.com/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cowboy.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cowboy.com/pages/terms-of-use
- group: agent
  href: https://artifacts.apis.io/cowboy/well-known/cowboy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cowboy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cowboy/well-known/cowboy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cowboy-security.txt
- group: auth
  href: https://artifacts.apis.io/cowboy/security/cowboy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cowboy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cowboy/security/cowboy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cowboy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cowboy.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/cowboy/terms/cowboy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cowboy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cowboy/privacy/cowboy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cowboy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cowboy/eligibility/cowboy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cowboy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cowboy/data-license/cowboy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cowboy-data-license.yml
created: '2026-07-17'
description: Cowboy is a Brussels-based mobility company that designs and manufactures premium connected electric bicycles for urban commuting. Its lineup — the Cruiser, Cruiser ST, Cross, and Cross ST — pairs a lightweight frame with removable batteries, integrated GPS tracking, crash detection, and its proprietary AdaptivePower motor assistance, all managed through the Cowboy mobile app. The company sells direct-to-consumer and through a network of 125+ service centers and mobile technicians across 40+ European cities, complemented by leasing, business, and student programs. Backed by Index Ventures, Cowboy operates a Shopify-based storefront and a connected-bike app platform; it does not publish a public developer API. This profile was added to the API Evangelist network as a portfolio-company lead and enriched with the company's real identity, legal, support, and security surfaces.
image: https://cdn.shopify.com/s/files/1/1772/1703/files/share-cruiser.jpg?v=1742228679
layout: provider
modified: '2026-07-18'
name: Cowboy
nav: Providers
network: true
overview: 'Cowboy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Electric Bikes, Micromobility, and Connected Devices.


  Cowboy''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cowboy/cowboy-2026-07-25T210617.png
security:
- kind: domain-security
  name: Cowboy Domain Security
  slug: cowboy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cowboy Vulnerability Disclosure
  slug: cowboy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cowboy
tags:
- Company
- Mobility
- Electric Bikes
- Micromobility
- Connected Devices
- Consumer Hardware
- Transportation
website: https://cowboy.com
---
