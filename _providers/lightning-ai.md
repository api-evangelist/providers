---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Lightning AI control-plane API used by the lightning-sdk Python SDK, the @lightningai/sdk JavaScript SDK and the lightning CLI to programmatically manage platform resources: Studios, Jobs, Deploym'
  name: Lightning AI Platform API
  slug: platform-api
- description: Hosted inference API that serves frontier and open models behind a Lightning API key, billed per token with a free monthly token allowance. Accessible through the litai Python client and through OpenA
  name: Lightning AI Model APIs
  slug: model-apis
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/lightning-ai/security/lightning-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightning-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightning.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lightning.ai/docs/platform/developers
- group: docs
  title: ''
  type: Documentation
  url: https://lightning.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://lightning.ai/docs/platform/developers/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://lightning.ai/docs/platform/overview/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://lightning.ai/docs/platform/overview/quick-start
- group: operate
  title: ''
  type: Support
  url: https://lightning.ai/community/
- group: company
  title: ''
  type: Blog
  url: https://lightning.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lightning-AI
- group: commercial
  title: ''
  type: Pricing
  url: https://lightning.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightning.ai/policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightning.ai/policies/
- group: operate
  title: ''
  type: ChangeLog
  url: https://lightning.ai/pages/releases/
- group: other
  title: ''
  type: OpenSource
  url: https://lightning.ai/open-source/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lightning.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://lightning.ai/docs/platform/security/compliance
- group: agent
  href: https://artifacts.apis.io/lightning-ai/llms/lightning-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightning-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/lightning-ai/packages/lightning-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lightning-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lightning-ai/packages/lightning-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lightning-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lightning-ai/cli/lightning-ai-cli.yml
  title: ''
  type: CLI
  url: cli/lightning-ai-cli.yml
- group: start
  href: https://artifacts.apis.io/lightning-ai/sandbox/lightning-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lightning-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/lightning-ai/authentication/lightning-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightning-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightning-ai/conventions/lightning-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightning-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightning-ai/errors/lightning-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightning-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lightning-ai/data-model/lightning-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightning-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/lightning-ai/lifecycle/lightning-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightning-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightning-ai/conformance/lightning-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightning-ai-conformance.yml
- group: operate
  href: https://artifacts.apis.io/lightning-ai/rate-limits/lightning-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightning-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lightning-ai/plans/lightning-ai-plans.yml
  title: ''
  type: Plans
  url: plans/lightning-ai-plans.yml
- group: operate
  href: https://artifacts.apis.io/lightning-ai/changelog/lightning-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightning-ai-changelog.yml
- group: other
  href: https://artifacts.apis.io/lightning-ai/compliance/lightning-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lightning-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lightning-ai/skills
created: '2026-07-17'
description: Lightning AI is an AI development platform from the team behind PyTorch Lightning. It provides cloud AI Studios (persistent GPU-backed development workspaces), ephemeral Sandboxes for running untrusted or agent-generated code, multi-node training and finetuning, batch and real-time inference deployments, and hosted Model APIs that expose frontier LLMs behind an API key. The platform is driven programmatically through the lightning-sdk Python SDK, the @lightningai/sdk JavaScript Sandbox SDK, and the lightning CLI, and is backed by a family of widely adopted open-source libraries including PyTorch Lightning, Lightning Fabric, LitServe, LitData, TorchMetrics and Thunder. Lightning AI runs as a fully managed cloud or inside a customer VPC (bring your own cloud), and is SOC 2 Type II and HIPAA certified.
finops:
- has_sources: true
  method: derived
  name: Lightning AI Finops
  primary_unit: ''
  service_category: ''
  slug: lightning-ai-finops
  template: true
image: https://avatars.githubusercontent.com/u/58386951?v=4
layout: provider
modified: '2026-07-19'
name: Lightning AI
nav: Providers
network: true
overview: 'Lightning AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, GPU Cloud, and Model Inference.


  Lightning AI''s developer surface includes documentation, API reference, getting-started guide, quickstart, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Lightning AI Plans
  plan_count: 4
  slug: lightning-ai-plans
random_paper: 11
rate_limits:
- limit_count: 0
  name: Lightning AI Rate Limits
  slug: lightning-ai-rate-limits
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 37.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.5
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 85.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 37.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightning-ai/lightning-ai-2026-07-25T225123.png
security:
- kind: authentication
  name: Lightning AI Authentication
  slug: lightning-ai-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Lightning AI Domain Security
  slug: lightning-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lightning-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- GPU Cloud
- Model Inference
- Model Training
- Developer Platform
- Sandbox
- LLM APIs
- Open Source
website: https://lightning.ai/
---
