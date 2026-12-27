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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for accessing dispensary data, maps, and tools as described on the FindWeedNY website.
  name: FindWeedNY API
  slug: findweedny-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/findweedny-com/llms/findweedny-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findweedny-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/findweedny-com/well-known/findweedny-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findweedny-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findweedny-com/hosts/findweedny-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findweedny-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findweedny-com/vendors/findweedny-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findweedny-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://findweedny.com/dispensaries/category/registered-org
- group: company
  title: ''
  type: Newsroom
  url: https://findweedny.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://findweedny.com/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FindWeedNY
- group: auth
  href: https://artifacts.apis.io/findweedny-com/security/findweedny-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findweedny-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findweedny.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite public docs.
  evidence:
  - status: 0
    url: https://api.findweedny.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FindWeedNY is an independent, open-data-driven directory of every licensed cannabis dispensary in New York State. It provides an interactive map, hours, directions, menus, deals, verified reviews, and free public datasets, updated daily from official NY OCM data. The service aims to help residents locate legal cannabis retailers across the state.
image: https://findweedny.com/images/og-image.png
layout: provider
modified: '2026-11-08'
name: FindWeedNY
nav: Providers
network: true
overview: 'FindWeedNY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, New York, Directory, Open Data, and Maps.


  FindWeedNY''s developer surface includes signup flow, changelog, and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 19.0
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FindWeedNY Domain Security
  slug: findweedny-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: findweedny-com
tags:
- Cannabis
- New York
- Directory
- Open Data
- Maps
website: https://findweedny.com/
---
