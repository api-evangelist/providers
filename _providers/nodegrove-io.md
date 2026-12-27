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
  href: https://artifacts.apis.io/nodegrove-io/llms/nodegrove-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nodegrove-io-llms.txt
- group: other
  href: https://artifacts.apis.io/nodegrove-io/hosts/nodegrove-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nodegrove-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nodegrove-io/vendors/nodegrove-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nodegrove-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nodegrove
- group: auth
  href: https://artifacts.apis.io/nodegrove-io/security/nodegrove-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nodegrove-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nodegrove.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nodegrove.io/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nodegrove.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nodegrove.io/terms
coverage:
  checked: '2026-11-19'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://nodegrove.io/guides/comfyui-api
  - status: 0
    url: https://api.nodegrove.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nodegrove provides independent numbers for running open AI models, offering free tools that benchmark model requirements, GPU costs, and performance. It aggregates data from measurements, cloud price comparisons, and open-source model specifications, presenting them in a transparent, citation-friendly format. The site includes guides, tools, and a monthly newsletter, all operated by its founder as a sole trader in Lithuania.
image: https://nodegrove.io/og.png?v=4
layout: provider
modified: '2026-11-19'
name: Nodegrove
nav: Providers
network: true
overview: 'Nodegrove is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Benchmarking, Open Source, GPU, and Independent.


  Nodegrove''s developer surface includes documentation and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nodegrove Domain Security
  slug: nodegrove-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nodegrove-io
tags:
- Artificial Intelligence
- Benchmarking
- Open Source
- GPU
- Independent
website: https://nodegrove.io/
---
