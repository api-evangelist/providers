---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/emmi-ai/security/emmi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emmi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emmi.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://noether-docs.emmi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://noether-docs.emmi.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://noether-docs.emmi.ai/autoapi/noether/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://noether-docs.emmi.ai/tutorials/getting_started_install_and_verify.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Emmi-AI
- group: company
  title: ''
  type: Blog
  url: https://emmi.ai/news
- group: operate
  title: ''
  type: Support
  url: https://emmi.ai/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emmi.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emmi.ai/imprint
- group: build
  href: https://artifacts.apis.io/emmi-ai/packages/emmi-ai-packages.yml
  title: ''
  type: Packages
  url: packages/emmi-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/emmi-ai/packages/emmi-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/emmi-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/emmi-ai/cli/emmi-ai-cli.yml
  title: ''
  type: CLI
  url: cli/emmi-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/emmi-ai/changelog/emmi-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emmi-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/emmi-ai/llms/emmi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emmi-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/emmi-ai/security/emmi-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emmi-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://emmi.ai/security-compliance
- group: design
  href: https://artifacts.apis.io/emmi-ai/lifecycle/emmi-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emmi-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/emmi-ai/plans/emmi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emmi-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emmi-ai/rate-limits/emmi-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emmi-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/emmi-ai/conformance/emmi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emmi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emmi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/emmi-ai/well-known/emmi-ai-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/emmi-ai-robots.txt
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Emmi-AI/noether
- group: commercial
  title: ''
  type: License
  url: https://raw.githubusercontent.com/Emmi-AI/noether/main/LICENSE.txt
- group: commercial
  href: https://artifacts.apis.io/emmi-ai/terms/emmi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emmi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emmi-ai/privacy/emmi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emmi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emmi-ai/compliance/emmi-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/emmi-ai-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/emmi-ai/data-license/emmi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emmi-ai-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: 'Emmi AI ships an open-source Python framework (emmiai-noether) and a CLI that run on the customer''s own CPU/GPU/SLURM hardware - there is no hosted service and no API: no api./app./platform./console./mcp. host resolves under emmi.ai, and every contract-discovery probe (openapi.json, agent-card.json, agent.json, every /.well-known/ path on both emmi.ai and noether-docs.emmi.ai) returned 404 or NXDOMAIN.'
  evidence:
  - status: 404
    url: https://emmi.ai/openapi.json
  - status: 404
    url: https://emmi.ai/.well-known/agent-card.json
  - status: 404
    url: https://noether-docs.emmi.ai/.well-known/agent.json
  - status: 404
    url: https://emmi.ai/api
  - status: 200
    url: https://pypi.org/pypi/emmiai-noether/json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Emmi AI is an Austrian engineering-AI company building Large Engineering Models (LEMs) - pre-trained, physics-accurate neural networks that replace traditional CAE/CFD solvers to deliver real-time, GPU-accelerated simulation and design validation for manufacturing, aerospace, semiconductor, and energy engineering. Its flagship open-source Noether framework (the emmiai-noether PyTorch package) provides transformer building blocks, a model/dataset/recipe zoo, and a command-line toolchain for training, fine-tuning, and deploying industrial physics models, alongside vertical products such as NeuralWing (aircraft wing validation), NeuralMould (injection moulding), and NeuralDEM (particulate flows). Emmi AI was acquired by Mistral AI in May 2026 to build an industrial AI stack.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emmi-ai.png
layout: provider
modified: '2026-08-17'
name: Emmi Ai
nav: Providers
network: true
overview: 'Emmi Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering AI, Physics Simulation, Machine Learning, and Deep Learning.


  Emmi Ai''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, changelog, and 23 more developer resources.'
plans:
- name: Emmi Ai Plans Pricing
  plan_count: 0
  slug: emmi-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Emmi Ai Rate Limits
  slug: emmi-ai-rate-limits
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 33.0
  provenance:
    conformance: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emmi-ai/emmi-ai-2026-07-25T213243.png
security:
- kind: domain-security
  name: Emmi Ai Domain Security
  slug: emmi-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Emmi Ai Trust Center
  slug: emmi-ai-trust-center
  summary_line: SOC 2 Type 2
slug: emmi-ai
tags:
- Company
- Engineering AI
- Physics Simulation
- Machine Learning
- Deep Learning
- Scientific Computing
- CAE
- CFD
- Manufacturing
- Open Source
website: https://emmi.ai
---
