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
- description: Travel planning API for journeys across the US and France, including Amtrak, Greyhound, FlixBus, and local transit.
  name: Andiamo API
  slug: andiamo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getandiamo-app/llms/getandiamo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getandiamo-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/getandiamo-app/well-known/getandiamo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getandiamo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getandiamo-app/hosts/getandiamo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getandiamo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getandiamo-app/vendors/getandiamo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getandiamo-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getandiamo.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getandiamo.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://getandiamo.app/guides/find-tgv-max-seats
- group: auth
  href: https://artifacts.apis.io/getandiamo-app/security/getandiamo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getandiamo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getandiamo.app/
coverage:
  checked: '2026-11-09'
  detail: Provider documentation is public HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC specifications.
  evidence:
  - status: 404
    url: https://api.getandiamo.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: 'Plan door-to-door journeys across the United States: Amtrak trains, Greyhound and FlixBus coaches on official schedules, real local-transit times in Boston and New York, inside Claude or ChatGPT. France is covered too, TGV Max included.'
image: https://getandiamo.app/en/opengraph-image?f6c5ec368d319084
layout: provider
modified: '2026-11-09'
name: Andiamo
nav: Providers
network: true
overview: 'Andiamo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Transportation, Journey, and Artificial Intelligence.


  Andiamo''s developer surface includes documentation and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getandiamo-app/getandiamo-app-2026-12-08T211947.png
security:
- kind: domain-security
  name: Andiamo Domain Security
  slug: getandiamo-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getandiamo-app
tags:
- Travel
- Transportation
- Journey
- Artificial Intelligence
website: https://getandiamo.app/
---
