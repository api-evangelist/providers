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
  href: https://artifacts.apis.io/trimresearch-com/hosts/trimresearch-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trimresearch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trimresearch-com/vendors/trimresearch-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trimresearch-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trimresearch-com/security/trimresearch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trimresearch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trimresearch.com
- group: company
  title: ''
  type: Blog
  url: https://trimresearch.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://trimresearch.com/feed/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/eg-trim/trim-transformer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trim-research
- group: other
  title: ''
  type: X
  url: https://x.com/trimresearch
coverage:
  checked: '2026-12-24'
  detail: trimresearch.com is a three-page Bear blog about its physics foundation model; it links only an open-source PyPI library (trim-transformer), and no API host, docs, spec, MCP server or agent card answers.
  evidence:
  - status: 200
    url: https://trimresearch.com
  - status: 200
    url: https://trimresearch.com/a-transformer-for-physics-models/
  - status: 404
    url: https://trimresearch.com/privacy/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Trim is a Y Combinator (Winter 2025) research company in San Francisco building a foundation model for physics: an AI model that simulates real-world physical systems evolving over time, such as predicting how waves move forward from a starting state. Its Trim Transformer uses Galerkin-type linear attention and looped (recurrent-depth) transformers, and is released as the open-source trim-transformer Python package. Trim does not publish a public web API or developer program.'
image: https://bear-images.sfo2.cdn.digitaloceanspaces.com/trim/1.webp
layout: provider
modified: '2026-12-24'
name: Trim
nav: Providers
network: true
overview: 'Trim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Physics Simulation, Foundation Models, Transformer, and Fluid Dynamics.


  Trim''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trim Domain Security
  slug: trimresearch-com-domain-security
  summary_line: TLSv1.3
slug: trimresearch-com
tags:
- Artificial Intelligence
- Physics Simulation
- Foundation Models
- Transformer
- Fluid Dynamics
website: https://trimresearch.com
---
