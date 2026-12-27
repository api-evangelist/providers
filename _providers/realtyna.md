---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The WPL API Plugin is a RESTful HTTP/JSON interface for the Realtyna WPL WordPress platform. It supports user account registration and management, authentication, retrieving active listing types, load
  name: Realtyna WPL API Plugin
  slug: wpl-api
- description: MLS Router API is an enterprise solution that aggregates and routes data across multiple MLS feeds, providing a single integration point for accessing normalized MLS listing data through a RESO-compli
  name: Realtyna MLS Router API
  slug: mls-router-api
- description: Organic RESO API provides standards-based access to real estate listing data using the RESO Web API specification, enabling developers to build applications consuming MLS data through a RESO-compliant
  name: Realtyna Organic RESO API
  slug: organic-reso-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/realtyna/plans/realtyna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realtyna-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/realtyna/rate-limits/realtyna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/realtyna-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/realtyna/finops/realtyna-finops.yml
  title: ''
  type: FinOps
  url: finops/realtyna-finops.yml
- group: auth
  href: https://artifacts.apis.io/realtyna/security/realtyna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realtyna-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://realtyna.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realtyna
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/realtyna
- group: company
  title: ''
  type: Website
  url: https://realtyna.com
- group: docs
  title: ''
  type: Documentation
  url: https://realtyna.com/api
- group: agent
  title: ''
  type: LlmsText
  url: https://realtyna.com/llms.txt
created: '2026-03-16'
description: Realtyna provides real estate technology including IDX, RESO Web API integrations, MLS data routing, and a WordPress-based property platform (WPL). Their API Plugin exposes the WPL platform via a RESTful, JSON-based HTTP interface for building custom front-ends and mobile applications. Realtyna also offers MLS API, Organic RESO API, and the MLS Router API for enterprise MLS integration.
finops:
- has_sources: false
  method: generated
  name: Realtyna Finops
  primary_unit: request
  service_category: API
  slug: realtyna-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realtyna.png
layout: provider
modified: '2026-04-28'
name: Realtyna
nav: Providers
network: true
overview: 'Realtyna is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, MLS, IDX, RESO, and WordPress.


  Realtyna''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Realtyna Plans Pricing
  plan_count: 3
  slug: realtyna-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Realtyna Rate Limits
  slug: realtyna-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/realtyna/realtyna-2026-06-20T192659.png
security:
- kind: domain-security
  name: Realtyna Domain Security
  slug: realtyna-domain-security
  summary_line: TLSv1.3 · DMARC
slug: realtyna
tags:
- Real Estate
- MLS
- IDX
- RESO
- WordPress
website: https://realtyna.com
---
