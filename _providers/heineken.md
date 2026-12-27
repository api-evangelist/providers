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
- description: Heineken operates an internal API portal under its HEIWAY platform used for B2B and partner integrations (distributors, on-trade customers, and internal systems). The portal is reached via developer.h
  name: Heineken HEIWAY API Portal
  slug: heineken-heiway-api-portal
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/heineken/security/heineken-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heineken-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heineken/security/heineken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heineken-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/The-Heineken-Company
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heineken
- group: company
  title: ''
  type: Website
  url: https://www.theheinekencompany.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.heineken.com/
- group: company
  title: ''
  type: Blog
  url: https://www.theheinekencompany.com/newsroom
created: '2026-05-05'
description: A Dutch multinational brewing company and one of the world's largest beer producers. Operates over 165 breweries across 70 countries producing iconic brands including Heineken, Amstel, Tecate, and Dos Equis. Maintains an internal HEIWAY API portal (api-portal.production.az.heiway.com) used for partner, distributor, and on-trade B2B integrations; access is gated and not openly published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heineken.png
layout: provider
modified: '2026-05-16'
name: Heineken
nav: Providers
network: true
overview: 'Heineken is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Beverages, Consumer Goods, Manufacturing, B2B Integration, and Food and Beverage.


  Heineken''s developer surface includes developer portal, engineering blog, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heineken/heineken-2026-06-20T182617.png
security:
- kind: domain-security
  name: Heineken Domain Security
  slug: heineken-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Heineken Vulnerability Disclosure
  slug: heineken-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: heineken
tags:
- Beverages
- Consumer Goods
- Manufacturing
- B2B Integration
- Food and Beverage
- Consumer Packaged Goods
website: https://www.theheinekencompany.com/
---
