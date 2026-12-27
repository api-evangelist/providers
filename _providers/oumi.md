---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_server: documented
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
  score: 8.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/oumi/plans/oumi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oumi-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://oumi.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://oumi.ai/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/oumi/security/oumi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oumi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oumi.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.oumi.ai
- group: start
  title: ''
  type: Portal
  url: https://platform.oumi.ai
- group: docs
  title: ''
  type: Documentation
  url: https://oumi.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://oumi.ai/docs/en/latest/api/oumi.html
- group: start
  title: ''
  type: GettingStarted
  url: https://oumi.ai/docs/en/latest/get_started/quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/oumi
- group: company
  title: ''
  type: Blog
  url: https://oumiai.substack.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oumi-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://oumi.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.oumi.ai/signin
- group: agent
  href: https://artifacts.apis.io/oumi/mcp/oumi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oumi-mcp.yml
- group: build
  href: https://artifacts.apis.io/oumi/cli/oumi-cli.yml
  title: ''
  type: CLI
  url: cli/oumi-cli.yml
- group: build
  href: https://artifacts.apis.io/oumi/packages/oumi-packages.yml
  title: ''
  type: Packages
  url: packages/oumi-packages.yml
- group: build
  href: https://artifacts.apis.io/oumi/packages/oumi-packages.yml
  title: ''
  type: SDKs
  url: packages/oumi-packages.yml
- group: operate
  href: https://artifacts.apis.io/oumi/changelog/oumi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oumi-changelog.yml
- group: design
  href: https://artifacts.apis.io/oumi/lifecycle/oumi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oumi-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/oumi/llms/oumi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oumi-llms.txt
- group: agent
  href: https://artifacts.apis.io/oumi/well-known/oumi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oumi-well-known.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oumi-ai/weights-lab
created: '2026-07-17'
description: Oumi (Open Universal Machine Intelligence) is an open-source, Apache-2.0 platform for ML engineers and researchers to train, fine-tune, evaluate, and deploy foundation models (LLMs and VLMs) through a single unified interface. It ships as a Python library and a first-party command-line tool (train, evaluate, infer, launch, deploy, analyze, synth, tune) covering the full model development lifecycle — data synthesis, supervised fine-tuning, DPO/preference learning, evaluation judges, quantization, hyperparameter tuning, and inference across local, cloud, and HPC targets. A hosted managed platform (platform.oumi.ai) adds a Free/Pro/Enterprise product layer, and an oumi-mcp Model Context Protocol server exposes Oumi to MCP-capable assistants such as Claude and Cursor. Backed by Obvious Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oumi.png
layout: provider
mcp_servers:
- description: Oumi ships a first-party Model Context Protocol (MCP) server, `oumi-mcp`, introduced in the v0.8 release (May 2026) for integration with MCP-capable assistants such as Claude and Cursor. It exposes Ou
  name: Oumi MCP Server
  slug: oumi-mcp
modified: '2026-10-06'
name: Oumi
nav: Providers
network: true
overview: 'Oumi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Economic Health, Artificial Intelligence, Machine Learning, and LLM.


  Oumi''s developer surface includes engineering blog, developer portal, documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
plans:
- name: Oumi Plans Pricing
  plan_count: 20
  slug: oumi-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 30.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 66.7
    discoverability: 55.0
    operational_transparency: 19.0
  previous_composite: 28.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oumi/oumi-2026-08-07T191044.png
security:
- kind: domain-security
  name: Oumi Domain Security
  slug: oumi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oumi
tags:
- Company
- Economic Health
- Artificial Intelligence
- Machine Learning
- LLM
- Foundation Models
- Fine-Tuning
- Model Training
- Open Source
- MLOps
- Developer Tools
- Inference
website: https://oumi.ai
---
