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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gardeners-almanac-app/llms/gardeners-almanac-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gardeners-almanac-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/gardeners-almanac-app/well-known/gardeners-almanac-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gardeners-almanac-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/gardeners-almanac-app/hosts/gardeners-almanac-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gardeners-almanac-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gardeners-almanac.app/articles/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gardeners-almanac.app/articles/privacy
- group: start
  title: ''
  type: Login
  url: https://gardeners-almanac.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://gardeners-almanac.app/articles/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://gardeners-almanac.app/articles/getting-started
- group: auth
  href: https://artifacts.apis.io/gardeners-almanac-app/security/gardeners-almanac-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gardeners-almanac-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gardeners-almanac.app/
coverage:
  checked: '2026-11-09'
  detail: The provider's public documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://gardeners-almanac.app/articles/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Gardener's Almanac provides personalized sowing, planting, and watering schedules computed from your garden's climate, not from generic printed calendars. The service offers real‑time watering advice based on weather data and soil checks you log, and maintains a permanent multi‑year record of everything you grow, helping gardeners plan and track their crops efficiently.
image: https://gardeners-almanac.app/articles/images/about-hero.jpg
layout: provider
modified: '2026-11-09'
name: Gardener's Almanac
nav: Providers
network: true
overview: 'Gardener''s Almanac is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Gardener''s Almanac''s developer surface includes changelog, getting-started guide, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 14.3
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gardeners-almanac-app/gardeners-almanac-app-2026-12-08T211417.png
security:
- kind: domain-security
  name: Gardener's Almanac Domain Security
  slug: gardeners-almanac-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gardeners-almanac-app
tags:
- Company
website: https://gardeners-almanac.app/
---
