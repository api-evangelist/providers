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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.angi.com/articles
- group: auth
  href: https://artifacts.apis.io/angies-list/security/angies-list-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/angies-list-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.angi.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/angies-list/security/angies-list-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angies-list-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/angies-list/well-known/angies-list-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angies-list-well-known.yml
- group: auth
  href: https://artifacts.apis.io/angies-list/well-known/angies-list-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angies-list-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.angi.com
created: '2026-07-17'
description: 'Angie’s List is a consumer marketplace for finding, reviewing, and hiring local home-service professionals — plumbers, electricians, roofers, landscapers, house cleaners, and hundreds of other trades. Founded in 1995 by Angie Hicks and William Oesterle, it pioneered member-submitted, verified reviews and letter-grade ratings of service providers across U.S. metro markets. In 2017 Angie’s List merged with HomeAdvisor to form ANGI Homeservices (now Angi Inc., NASDAQ: ANGI, part of IAC), and in 2021 the consumer brand and website were rebranded from angieslist.com to angi.com. Angi is a consumer/pro home-services platform and does not currently publish a public developer API program; this API Evangelist profile tracks its public web and security surface. Surfaced as a portfolio company of Battery Ventures.'
image: https://www.angi.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Angie’s List
nav: Providers
network: true
overview: 'Angie’s List is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, Reviews, and Ratings.


  Angie’s List''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 5.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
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
    developer_ergonomics: 2.4
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Angie’s List Domain Security
  slug: angies-list-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Angie’s List Vulnerability Disclosure
  slug: angies-list-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: angies-list
tags:
- Company
- Home Services
- Marketplace
- Reviews
- Ratings
- Local Services
- Consumer
- Contractors
website: https://www.angi.com
---
