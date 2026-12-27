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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: documented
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
  score: 12.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The IATA Open API Hub aggregates airline-published APIs covering flight status, customer flight info, destinations, port lists, ticket validation, baggage claims, pet travel, and verifiable credential
  name: IATA Open API Hub
  slug: iata-open-api-hub
- description: ONE Record is IATA's standard for data sharing in air cargo, defining a single record view of shipments accessible across stakeholders via standardized APIs and a shared data model.
  name: IATA ONE Record
  slug: one-record
- description: NDC is an XML-based data transmission standard that enhances the capability of communications between airlines and travel agents, enabling rich content and personalized offers across the airline distr
  name: IATA New Distribution Capability (NDC)
  slug: ndc
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/iata/plans/iata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/iata/rate-limits/iata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iata/finops/iata-finops.yml
  title: ''
  type: FinOps
  url: finops/iata-finops.yml
- group: auth
  href: https://artifacts.apis.io/iata/security/iata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iata/security/iata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iata-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/international-air-transport-association-iata
- group: start
  title: ''
  type: Portal
  url: https://developer.iata.org/en/
- group: other
  title: ''
  type: Hub
  url: https://api.developer.iata.org/hub/
- group: company
  title: ''
  type: Website
  url: https://www.iata.org/
- group: operate
  title: ''
  type: Support
  url: https://www.iata.org/en/contact-us/
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/airtechzone
- group: company
  title: ''
  type: Blog
  url: https://www.iata.org/api/rss/pressrelease
created: '2025-03-01'
description: The International Air Transport Association (IATA) is the global trade association representing and serving the airline industry. IATA sets standards for the aviation industry, promotes cooperation among airlines, and operates an Open API Hub providing access to airline-published APIs for flight status, destinations, baggage, ticket validation, cargo, digital identity, and related aviation data services.
finops:
- has_sources: false
  method: generated
  name: IATA Finops
  primary_unit: request
  service_category: API
  slug: iata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iata.png
layout: provider
modified: '2026-04-28'
name: IATA
nav: Providers
network: true
overview: 'IATA is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Airlines, Airports, Aviation, Cargo, and Standards.


  IATA''s developer surface includes developer portal, support, code examples, engineering blog, and 8 more developer resources.'
plans:
- name: IATA Plans Pricing
  plan_count: 3
  slug: iata-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: IATA Rate Limits
  slug: iata-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 15.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 16.7
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iata/iata-2026-06-20T183109.png
security:
- kind: domain-security
  name: IATA Domain Security
  slug: iata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IATA Vulnerability Disclosure
  slug: iata-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iata
tags:
- Airlines
- Airports
- Aviation
- Cargo
- Standards
- Travel
website: https://www.iata.org/
---
