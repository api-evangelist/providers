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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Documentation site provides information about Deepdrive's platform but no machine-readable API contract was found.
  name: Deepdrive API
  slug: deepdrive-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/deepdrive/llms/deepdrive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepdrive-llms.txt
- group: agent
  href: https://artifacts.apis.io/deepdrive/well-known/deepdrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepdrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepdrive/hosts/deepdrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepdrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepdrive/vendors/deepdrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepdrive-vendors.yml
- group: build
  href: https://artifacts.apis.io/deepdrive/packages/deepdrive-packages.yml
  title: ''
  type: SDKs
  url: packages/deepdrive-packages.yml
- group: build
  href: https://artifacts.apis.io/deepdrive/packages/deepdrive-packages.yml
  title: ''
  type: Packages
  url: packages/deepdrive-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://deepdrive.io/blog/building-on-unreal.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.deepdrive.io/docs/tutorial/cloud/cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.deepdrive.io/
- group: auth
  href: https://artifacts.apis.io/deepdrive/security/deepdrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepdrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepdrive.io
coverage:
  checked: '2026-10-22'
  detail: Docs are served as a JavaScript-rendered GitBook site, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://docs.deepdrive.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: Deepdrive is a technology-focused company identified through the API Evangelist secondary-market harvest. Public information about its services, products, or API offerings is currently limited, and no official website or detailed documentation could be located during profiling. The entry serves as a placeholder pending further verification and discovery of authoritative sources.
image: https://deepdrive.io/assets/img/cam-depth3.jpg
layout: provider
modified: '2026-10-22'
name: Deepdrive
nav: Providers
network: true
overview: 'Deepdrive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Automotive, Artificial Intelligence, and Data.


  Deepdrive''s developer surface includes engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepdrive/deepdrive-2026-11-03T130422.png
security:
- kind: domain-security
  name: Deepdrive Domain Security
  slug: deepdrive-domain-security
  summary_line: TLSv1.3 · HSTS
slug: deepdrive
tags:
- Company
- Technology
- Automotive
- Artificial Intelligence
- Data
website: https://deepdrive.io
---
