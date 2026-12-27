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
- group: agent
  href: https://artifacts.apis.io/bindwell/llms/bindwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bindwell-llms.txt
- group: other
  href: https://artifacts.apis.io/bindwell/hosts/bindwell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bindwell-hosts.yml
- group: other
  href: https://artifacts.apis.io/bindwell/vendors/bindwell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bindwell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bindwell/security/bindwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bindwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bindwell.com/en-us
- group: company
  title: ''
  type: Blog
  url: https://bindwell.com/posts
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any probed host.
  evidence:
  - status: 0
    url: https://api.bindwell.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Bindwell is an AI-driven molecular discovery startup focused on designing novel molecules using large-scale data and compute. The company aims to accelerate drug discovery and materials science by training a single model on all raw experimental inputs and outputs, enabling rapid generation of candidate compounds. Founded by Tyler Rose and Navvye Anand, Bindwell is backed by Y Combinator and General Catalyst, and has raised $6M to build its platform.
image: https://bindwell.com/og-image.png
layout: provider
modified: '2026-12-10'
name: Bindwell
nav: Providers
network: true
overview: 'Bindwell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Molecular Discovery, Biotechnology, Startups, and Y Combinator.


  Bindwell''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.89
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance:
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
security:
- kind: domain-security
  name: Bindwell Domain Security
  slug: bindwell-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bindwell
tags:
- Artificial Intelligence
- Molecular Discovery
- Biotechnology
- Startups
- Y Combinator
website: https://bindwell.com/en-us
---
