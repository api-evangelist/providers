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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/amd/security/amd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amd-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amd
- group: company
  title: ''
  type: Website
  url: https://www.amd.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amd/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amd/gaia
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amd/ZenDNN-pytorch-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amd/ZenDNN-tensorflow-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amd/embedded-x86-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/amd/ai-pc-evals
created: '2026-05-05'
description: A multinational semiconductor company designing high-performance processors, graphics cards, and adaptive computing solutions. Competes in data center, gaming, and embedded markets with its Ryzen, EPYC, and Radeon product lines.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amd.png
layout: provider
modified: '2026-05-05'
name: AMD
nav: Providers
network: true
overview: AMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Technology, Processors, and Graphics.
random_paper: 26
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 5
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 33.9
    operational_transparency: 4.8
  previous_composite: 3.5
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
screenshot: https://apis.io/screenshots/amd/amd-2026-06-20T171858.png
security:
- kind: domain-security
  name: AMD Domain Security
  slug: amd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amd
tags:
- Semiconductors
- Technology
- Processors
- Graphics
website: https://www.amd.com/
---
