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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://amersports.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amersports.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amersports.com/site-terms
- group: operate
  title: ''
  type: Support
  url: https://amersports.com/contacts
- group: company
  title: ''
  type: Blog
  url: https://amersports.com/newsroom
- group: auth
  href: https://artifacts.apis.io/amer-sports/well-known/amer-sports-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amer-sports-security.txt
- group: agent
  href: https://artifacts.apis.io/amer-sports/well-known/amer-sports-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amer-sports-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amer-sports/security/amer-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amer-sports-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amer-sports/security/amer-sports-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amer-sports-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://amersports.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/amer-sports/terms/amer-sports-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amer-sports-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amer-sports/privacy/amer-sports-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amer-sports-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/amer-sports/data-license/amer-sports-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amer-sports-data-license.yml
created: '2026-07-17'
description: Amer Sports is a global group of premium sports and outdoor brands with Nordic roots and more than 75 years of history, employing roughly 15,400 people and selling products in over 100 countries. Its portfolio spans ten brands including Arc'teryx, Salomon, Wilson, Peak Performance, Atomic, Armada, ATEC, DeMarini, EvoShield and Louisville Slugger, covering technical apparel, footwear, winter sports, racquet sports and ball sports equipment. Amer Sports was added to the API Evangelist network as a portfolio company of Hongshan (formerly Sequoia Capital China). As a consumer sports and outdoor manufacturer it publishes a corporate and investor web presence and a security.txt contact, but no public developer portal, API documentation, or machine-readable API specification was found during enrichment.
image: https://amersports.com/favicon.ico
layout: provider
modified: '2026-07-17'
name: Amer Sports
nav: Providers
network: true
overview: 'Amer Sports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sports, Outdoor, and Apparel.


  Amer Sports'' developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amer-sports/amer-sports-2026-07-25T200039.png
security:
- kind: domain-security
  name: Amer Sports Domain Security
  slug: amer-sports-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amer Sports Vulnerability Disclosure
  slug: amer-sports-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: amer-sports
tags:
- Company
- Consumer
- Sports
- Outdoor
- Apparel
- Footwear
- Sporting Goods
- Retail
- Fashion
website: https://amersports.com
---
