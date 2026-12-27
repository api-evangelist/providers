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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.turnoverbnb.com
  baseurl_source: declared
  description: The Turno External API v2 lets approved partners read and modify their Turno (formerly TurnoverBnB) account data — properties, bookings, cleaners, assignments, projects, problems, reviews, blocked dat
  name: Turno External API v2
  slug: turno-external-api-v2
- baseURL: https://api.turnoverbnb.com
  baseurl_source: declared
  description: DEPRECATED predecessor to the current Turno External API v2. Partners on legacy integrations may still find v1 documented as a published Postman collection (SztHWkEE) under /api/ext.1.0/*; new integra
  name: TurnoverBnB External API v1 (deprecated)
  slug: turnoverbnb-external-api-v1-deprecated
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/turno/security/turno-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turno-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turno/security/turno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://turno.com
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.turnoverbnb.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.turno.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://turno.com/privacy-policy/
created: '2026-12-24'
description: Turno (formerly TurnoverBnB) is a turnover management platform for short-term rental hosts. It provides a web application and dedicated mobile apps for hosts and cleaners to schedule, coordinate and pay for cleanings between guest stays, integrations with booking and property-management platforms, and an External API (v2) that lets approved partners read and modify account data for custom integrations.
examples:
- key_count: 4
  name: Turno External Api V2.Postman_Collection
  slug: turno-external-api-v2.postman_collection
- key_count: 4
  name: Turnoverbnb External Api V1.Postman_Collection
  slug: turnoverbnb-external-api-v1.postman_collection
image: https://postman-image-service.postman.com/api/cloudinary-proxy/postman/image/upload/t_team_logo_pubdoc/v1/team/e489a9a331855b42386cda150eed4740e90efd3ac80096e7fa4992c90758d450
layout: provider
modified: '2026-12-25'
name: Turno
nav: Providers
network: true
overview: 'Turno publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: External API v2 and TurnoverBnB External API v1 (deprecated). Tagged areas include Company, Short-Term Rental, Vacation Rentals, Cleaning, and Turnover Management.


  Turno''s developer surface includes API reference and 5 more developer resources.'
random_paper: 8
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.95
  coverage:
    artifact_dirs: 4
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 49.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Turno Domain Security
  slug: turno-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Turno Vulnerability Disclosure
  slug: turno-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: turno
tags:
- Company
- Short-Term Rental
- Vacation Rentals
- Cleaning
- Turnover Management
- Property Management
- Airbnb
website: https://turno.com
---
