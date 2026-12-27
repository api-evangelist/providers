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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/memverge/security/memverge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memverge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memverge.ai
- group: start
  title: ''
  type: Portal
  url: https://memverge.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.memverge.com/MMCloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.memverge.com/MMCloud/3.1/User%20Guide/Reference%20Guides/cli_summary/
- group: company
  title: ''
  type: Blog
  url: https://memverge.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MemVerge
- group: build
  href: https://artifacts.apis.io/memverge/cli/memverge-cli.yml
  title: ''
  type: CLI
  url: cli/memverge-cli.yml
- group: build
  href: https://artifacts.apis.io/memverge/packages/memverge-packages.yml
  title: ''
  type: Packages
  url: packages/memverge-packages.yml
- group: build
  href: https://artifacts.apis.io/memverge/packages/memverge-packages.yml
  title: ''
  type: SDKs
  url: packages/memverge-packages.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/memverge/semantic-router
created: '2026-07-17'
description: MemVerge is a memory and AI-infrastructure software company whose Memory Machine and Memory Machine Cloud (MMCloud) platforms virtualize and orchestrate memory and compute for AI, high-performance computing, and life-sciences workloads. MMCloud is operated through the OpCenter control plane and the first-party "float" command-line interface, which submits, migrates, checkpoints, and monitors containerized jobs across cloud and on-prem infrastructure, with spot-instance resiliency (SpotSurfer / WaveRider). MemVerge integrates with Nextflow, Snakemake, and Flyte through open-source plugins and SDKs published on its GitHub organization. Originally surfaced as a Lightspeed Venture Partners portfolio company, this profile is enriched from MemVerge's public documentation, CLI reference, and GitHub org.
image: https://avatars.githubusercontent.com/u/14129818?v=4
layout: provider
modified: '2026-07-20'
name: MemVerge
nav: Providers
network: true
overview: 'MemVerge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Memory, AI Infrastructure, GPU, and Cloud Computing.


  MemVerge''s developer surface includes developer portal, documentation, API reference, engineering blog, CLI, and 6 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 50.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memverge/memverge-2026-08-07T172511.png
security:
- kind: domain-security
  name: MemVerge Domain Security
  slug: memverge-domain-security
  summary_line: TLSv1.3
slug: memverge
tags:
- Company
- Memory
- AI Infrastructure
- GPU
- Cloud Computing
- High Performance Computing
- Kubernetes
- CLI
- Nextflow
- Life Sciences
website: https://memverge.ai
---
