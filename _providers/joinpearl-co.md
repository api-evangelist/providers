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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pearl provides a travel passport app API for accessing curated recommendations of restaurants, hotels, bars, wineries, tours, museums, flights and cars.
  name: Pearl API
  slug: pearl
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/joinpearl-co/llms/joinpearl-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joinpearl-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/joinpearl-co/well-known/joinpearl-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joinpearl-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/joinpearl-co/hosts/joinpearl-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joinpearl-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/joinpearl-co/vendors/joinpearl-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joinpearl-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinpearl.co/terms
- group: operate
  title: ''
  type: Support
  url: https://joinpearl.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinpearl.co/privacy
- group: other
  title: ''
  type: Leadership
  url: https://joinpearl.co/team
- group: auth
  href: https://artifacts.apis.io/joinpearl-co/security/joinpearl-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinpearl-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinpearl.co/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://app.joinpearl.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Pearl is a travel passport app that curates restaurants, hotels, bars, wineries, tours, museums, flights and cars, recommended by trusted community members. Users log their visits, earn points, and share curated itineraries, creating a personalized map of favorite places worldwide.
image: https://joinpearl.co/og-image-wide.jpg?v=20260623
layout: provider
modified: '2026-11-13'
name: Pearl
nav: Providers
network: true
overview: 'Pearl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, App, Community, Recommendations, and Lifestyle.


  Pearl''s developer surface includes support and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joinpearl-co/joinpearl-co-2026-12-08T221945.png
security:
- kind: domain-security
  name: Pearl Domain Security
  slug: joinpearl-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joinpearl-co
tags:
- Travel
- App
- Community
- Recommendations
- Lifestyle
website: https://joinpearl.co/
---
