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
  href: https://artifacts.apis.io/revolve-surgical/hosts/revolve-surgical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revolve-surgical-hosts.yml
- group: other
  href: https://artifacts.apis.io/revolve-surgical/vendors/revolve-surgical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revolve-surgical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/revolve-surgical/security/revolve-surgical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revolve-surgical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revolvesurgical.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revolve-surgical
coverage:
  checked: '2026-12-23'
  detail: Revolve Surgical sells a table-mounted surgical robot (hardware); its Webflow site is a single page (the sitemap lists only the homepage) with no developer, docs or API links, api.revolvesurgical.com serves no contract, and its GitHub organization has no public repositories.
  evidence:
  - status: 200
    url: https://www.revolvesurgical.com/
  - status: 200
    url: https://www.revolvesurgical.com/sitemap.xml
  - status: 404
    url: https://www.revolvesurgical.com/docs
  - status: 404
    url: https://www.revolvesurgical.com/api
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Revolve Surgical is a Y Combinator (Summer 2021) medical robotics company building a surgical robot designed for every operating room, including outpatient centers. Its system mounts directly to the operating table (zero footprint), uses 5mm wristed instruments with natural force feedback and modular arms for tissue retraction and vision, and is priced to be comparable to laparoscopy. It is a hardware company and publishes no public developer API.
image: https://cdn.prod.website-files.com/65b3c087a187154f99c5173c/65c3d13bb50de57e0e2de501_256x256.png
layout: provider
modified: '2026-12-23'
name: Revolve Surgical
nav: Providers
network: true
overview: Revolve Surgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Robotics, Surgical Robotics, and Hardware.
random_paper: 34
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revolve Surgical Domain Security
  slug: revolve-surgical-domain-security
  summary_line: TLSv1.3 · HSTS
slug: revolve-surgical
tags:
- Company
- Medical Devices
- Medical Robotics
- Surgical Robotics
- Hardware
- Healthcare
website: https://revolvesurgical.com/
---
