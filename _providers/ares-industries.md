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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ares-industries/hosts/ares-industries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ares-industries-hosts.yml
- group: other
  href: https://artifacts.apis.io/ares-industries/vendors/ares-industries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ares-industries-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ares-industries/security/ares-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ares-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aresindustries.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ares-industries
coverage:
  checked: '2026-12-09'
  detail: Ares Industries' only web presence is a single-page Webflow marketing site for its Goose and Maverick munitions; it links no docs, developer portal or API host, api.aresindustries.com and docs.aresindustries.com do not resolve, and its GitHub org holds only forks of ardupilot and px4.
  evidence:
  - status: 200
    url: https://www.aresindustries.com/
  - status: 404
    url: https://www.aresindustries.com/llms.txt
  - status: 0
    url: https://api.aresindustries.com/
  - status: 200
    url: https://github.com/ares-industries
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: Ares Industries is a Y Combinator-backed U.S. defense manufacturer building low-cost, mass-manufacturable subsonic strike munitions. Its Goose (roughly 20 lb payload out to 100 miles) and Maverick (roughly 100 lb payload out to 1,000 miles) systems launch from containerized CONEX launchers and are designed for automotive-scale production and export to allied forces. The company publishes no public API, developer program or documentation.
image: https://cdn.prod.website-files.com/68a42112770c6509bd548b4e/68c29493f3f1c3e9fc0293f9_ARES_Webclip.png
layout: provider
modified: '2026-12-09'
name: Ares Industries
nav: Providers
network: true
overview: Ares Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Aerospace, Munitions, and Manufacturing.
random_paper: 10
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.67
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Ares Industries Domain Security
  slug: ares-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ares-industries
tags:
- Company
- Defense
- Aerospace
- Munitions
- Manufacturing
- Hardware
website: https://www.aresindustries.com/
---
