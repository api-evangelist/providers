---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Marvel Agentic Access
  operation_count: 13
  slug: marvel-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel character resources.
  name: Marvel Characters API
  slug: marvel-characters-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel comic resources.
  name: Marvel Comics API
  slug: marvel-comics-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel creator resources.
  name: Marvel Creators API
  slug: marvel-creators-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel event (crossover storyline) resources.
  name: Marvel Events API
  slug: marvel-events-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel series resources.
  name: Marvel Series API
  slug: marvel-series-api
- baseURL: https://gateway.marvel.com/v1/public
  baseurl_source: declared
  description: Marvel story resources.
  name: Marvel Stories API
  slug: marvel-stories-api
artifact_total: 20
collections:
- collection_type: open
  name: Marvel Comics Characters API
  slug: open-marvel-characters-api
- collection_type: open
  name: Marvel Characters Comics API
  slug: open-marvel-comics-api
- collection_type: open
  name: Marvel Comics Characters Creators API
  slug: open-marvel-creators-api
- collection_type: open
  name: Marvel Comics Characters Events API
  slug: open-marvel-events-api
- collection_type: open
  name: Marvel Comics Characters Series API
  slug: open-marvel-series-api
- collection_type: open
  name: Marvel Comics Characters Stories API
  slug: open-marvel-stories-api
- collection_type: open
  name: Marvel Comics API
  slug: open-marvel
common:
- group: commercial
  href: https://artifacts.apis.io/marvel/plans/marvel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marvel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marvel/rate-limits/marvel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marvel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marvel/finops/marvel-finops.yml
  title: ''
  type: FinOps
  url: finops/marvel-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.marvel.com/articles
- group: agent
  href: https://artifacts.apis.io/marvel/agentic-access/marvel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marvel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marvel/security/marvel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marvel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marvel/authentication/marvel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marvel-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marvel-entertainment
- group: start
  title: ''
  type: Portal
  url: https://developer.marvel.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.marvel.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.marvel.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://developer.marvel.com/docs
- group: company
  title: ''
  type: Website
  url: https://www.marvel.com/
- group: design
  href: https://artifacts.apis.io/marvel/lifecycle/marvel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marvel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/marvel/lifecycle/marvel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/marvel-lifecycle.yml
created: '2026-03-16'
description: The Marvel Comics API is a tool for developers to access data from over 70 years of Marvel comics, including characters, series, events, creators, and stories. The API requires authentication via an API key and is available through the Marvel Developer Portal.
finops:
- has_sources: false
  method: generated
  name: Marvel Finops
  primary_unit: request
  service_category: API
  slug: marvel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marvel.png
layout: provider
modified: '2026-10-06'
name: Marvel
nav: Providers
network: true
overview: 'Marvel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Characters API, Comics API, Creators API, and 3 more. Tagged areas include Characters, Comics, Entertainment, Event, and Media.


  The Marvel catalog on APIs.io includes 1 Spectral governance ruleset.


  Marvel''s developer surface includes engineering blog, authentication, developer portal, signup flow, documentation, and 10 more developer resources.'
plans:
- name: Marvel Plans Pricing
  plan_count: 3
  slug: marvel-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Marvel Rate Limits
  slug: marvel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Marvel API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: marvel-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 37.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 52.4
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/marvel/marvel-2026-10-11T191114.png
security:
- kind: authentication
  name: Marvel Authentication
  slug: marvel-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Marvel Domain Security
  slug: marvel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marvel
tags:
- Characters
- Comics
- Entertainment
- Event
- Media
- Series
- Stories
website: https://www.marvel.com/
---
