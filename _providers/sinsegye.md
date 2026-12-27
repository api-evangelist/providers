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
- description: API documentation for Sinsegye's industrial automation platform, covering I/O modules and system management.
  name: Sinsegye API
  slug: sinsegye-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sinsegye/llms/sinsegye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sinsegye-llms.txt
- group: other
  href: https://artifacts.apis.io/sinsegye/hosts/sinsegye-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sinsegye-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sinsegye.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sinsegye.com/docs/MetaOS-Quick-Start
- group: docs
  title: ''
  type: Documentation
  url: https://help.sinsegye.com/
- group: auth
  href: https://artifacts.apis.io/sinsegye/security/sinsegye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinsegye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sinsegye.com
coverage:
  checked: '2026-12-21'
  detail: Documentation pages are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or gRPC specs were found.
  evidence:
  - status: 200
    url: https://help.sinsegye.com/docs/io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sinsegye is a product‑driven industrial automation company originating from the Institute of Computing Technology at the Chinese Academy of Sciences. It develops integrated PLC, industrial computers, motion controllers, and edge servers, delivering stable, efficient solutions for advanced manufacturing, new energy, and process industries. The company operates from Shenzhen, China, and offers a broad portfolio including MetaOS, SF, SE, and SD product lines.
image: https://ecdn6-nc.globalso.com/upload/p/1596/image_other/2026-11/logo-brand-all-cold-red-cut.png
layout: provider
modified: '2026-12-21'
name: Sinsegye
nav: Providers
network: true
overview: 'Sinsegye is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial Automation, PLC, Motion Control, and Edge Computing.


  Sinsegye''s developer surface includes getting-started guide, documentation, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sinsegye Domain Security
  slug: sinsegye-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sinsegye
tags:
- Company
- Industrial Automation
- PLC
- Motion Control
- Edge Computing
website: https://www.sinsegye.com
---
