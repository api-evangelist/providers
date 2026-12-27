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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner integration API for accessing Meitre's restaurant reservations, availability, and guest data. Documentation is behind an authenticated developer portal at meitre-api.com; access is arranged vi
  name: Meitre Partner API
  slug: meitre-partner-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://meitre.com/blog/
- group: auth
  href: https://artifacts.apis.io/meitre/security/meitre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meitre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meitre.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://meitre-api.com/
- group: docs
  title: ''
  type: APIReference
  url: https://meitre-api.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.meitre.com/en/client-signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.meitre.com/terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.meitre.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/meitre/mcp/meitre-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meitre-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meitre/well-known/meitre-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meitre-well-known.yml
- group: agent
  href: https://artifacts.apis.io/meitre/llms/meitre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meitre-llms.txt
- group: commercial
  href: https://artifacts.apis.io/meitre/terms/meitre-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meitre-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meitre/privacy/meitre-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meitre-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meitre/eligibility/meitre-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meitre-eligibility.yml
created: '2026-07-17'
description: Meitre is the leading online reservations, guest, and revenue management platform for the world's top restaurants, with a strong presence across Latin America. It provides a hardware-agnostic, white-label toolkit that lets restaurants manage reservations, availability, waitlists, and guest relationships from a single centralized system. Meitre's algorithms automatically manage table availability by analyzing the setup of each area of a restaurant and demand for each slot, and can require credit-card guarantees to virtually eliminate no-shows. Restaurants pay a fixed monthly fee (no commission), and Meitre exposes a partner integration API at meitre-api.com plus an MCP server for AI-powered natural-language restaurant booking.
image: https://meitre.com/favicon.ico
layout: provider
mcp_servers:
- description: ''
  name: Meitre MCP Server
  slug: meitre
modified: '2026-10-06'
name: Meitre
nav: Providers
network: true
overview: 'Meitre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Reservations, Hospitality, and Booking.


  Meitre''s developer surface includes engineering blog, API reference, signup flow, and 11 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meitre/meitre-2026-08-07T172434.png
security:
- kind: domain-security
  name: Meitre Domain Security
  slug: meitre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meitre
tags:
- Company
- Restaurant
- Reservations
- Hospitality
- Booking
- Guest Management
- Revenue Management
- Food and Beverage
- Latin America
website: https://meitre.com
---
