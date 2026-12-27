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
- description: API for Cruisebound platform providing cruise booking and travel data.
  name: Cruisebound API
  slug: cruisebound-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cruisebound/llms/cruisebound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cruisebound-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cruisebound.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.cruisebound.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cruisebound.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cruisebound.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cruisebound
- group: other
  href: https://artifacts.apis.io/cruisebound/hosts/cruisebound-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cruisebound-hosts.yml
- group: other
  href: https://artifacts.apis.io/cruisebound/vendors/cruisebound-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cruisebound-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cruisebound/security/cruisebound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cruisebound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cruisebound.com
coverage:
  checked: '2026-10-12'
  detail: OpenAPI spec at https://api.cruisebound.com/openapi.json requires Bearer authentication.
  evidence:
  - status: 401
    url: https://api.cruisebound.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-11'
description: Cruisebound is a startup focused on providing innovative travel solutions that integrate cruise booking, itinerary planning, and personalized travel experiences. The company aims to simplify the cruise selection process through a user-friendly platform, leveraging APIs to connect travelers with cruise lines, ports, and ancillary services. While still in early stages, Cruisebound is building its digital infrastructure to offer developers access to travel data and booking capabilities, positioning itself as a future player in the maritime tourism ecosystem.
image: https://www.cruisebound.com/img/logo-transparent.png
layout: provider
modified: '2026-10-11'
name: Cruisebound
nav: Providers
network: true
overview: 'Cruisebound is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Cruise, Booking, and Travel Tech.


  Cruisebound''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cruisebound/cruisebound-2026-11-03T125706.png
security:
- kind: domain-security
  name: Cruisebound Domain Security
  slug: cruisebound-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cruisebound
tags:
- Company
- Travel
- Cruise
- Booking
- Travel Tech
website: https://cruisebound.com
---
