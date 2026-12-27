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
- group: auth
  href: https://artifacts.apis.io/projectx/security/projectx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.projectx.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://infinity.projectx.cloud/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://infinity.projectx.cloud/pricing
- group: operate
  title: ''
  type: Support
  url: https://infinity.projectx.cloud/contact
- group: start
  title: ''
  type: SignUp
  url: https://infinity.projectx.cloud/
- group: agent
  href: https://artifacts.apis.io/projectx/llms/projectx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectx-llms.txt
created: '2026-07-17'
description: ProjectX is a San Francisco-based Y Combinator (Spring 2026) startup building Infinity (InfinityOS), a cloud operating system designed for AI agents. Infinity lets agents and humans orchestrate GPU workloads through a chat interface rather than traditional APIs, running multiple Windows and Linux applications — such as Blender, VS Code, DaVinci Resolve, Unreal Engine, and Isaac Sim — simultaneously, each on its own independent compute and GPU inside a single shared browser-based workspace with sub-minute cold starts. A public API, developer docs, status page, changelog, and blog are announced as coming soon; no programmatic API surface is published yet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/projectx.png
layout: provider
modified: '2026-07-20'
name: Projectx
nav: Providers
network: true
overview: 'Projectx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Operating System, AI Agents, and GPU.


  Projectx''s developer surface includes documentation, pricing, support, signup flow, and 3 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/projectx/projectx-2026-09-02T152136.png
security:
- kind: domain-security
  name: Projectx Domain Security
  slug: projectx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: projectx
tags:
- Company
- Cloud
- Operating System
- AI Agents
- GPU
- Compute
- Cloud Computing
- Infrastructure
- Developer Tools
- Y Combinator
website: https://www.projectx.cloud/
---
