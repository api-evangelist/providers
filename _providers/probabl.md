---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The Anthropic Compatible Agent API from Probabl — 1 operation(s) for anthropic compatible agent.
  name: Probabl Anthropic Compatible Agent API
  slug: probabl-anthropic-compatible-agent-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The Health API from Probabl — 1 operation(s) for health.
  name: Probabl Health API
  slug: probabl-health-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The identity API from Probabl — 22 operation(s) for identity.
  name: Probabl Identity API
  slug: probabl-identity-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The Liveness API from Probabl — 1 operation(s) for liveness.
  name: Probabl Liveness API
  slug: probabl-liveness-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The LLM Provider API from Probabl — 3 operation(s) for llm provider.
  name: Probabl LLM Provider API
  slug: probabl-llm-provider-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The OpenAI Compatible Agent API from Probabl — 3 operation(s) for openai compatible agent.
  name: Probabl OpenAI Compatible Agent API
  slug: probabl-openai-compatible-agent-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The projects API from Probabl — 19 operation(s) for projects.
  name: Probabl Projects API
  slug: probabl-projects-api
- baseURL: https://api.skore.probabl.ai
  baseurl_source: declared
  description: The Readiness API from Probabl — 1 operation(s) for readiness.
  name: Probabl Readiness API
  slug: probabl-readiness-api
artifact_total: 29
common:
- group: commercial
  href: https://artifacts.apis.io/probabl/plans/probabl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/probabl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/probabl/rate-limits/probabl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/probabl-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.probabl.ai/rss.xml
- group: other
  href: https://artifacts.apis.io/probabl/capabilities/probabl-capability-edges.yml
  title: Probabl Business Capability Map
  type: CapabilityMap
  url: capabilities/probabl-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/probabl/overlays/probabl-skore-hub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/probabl-skore-hub-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://probabl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skore.probabl.ai/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://api.skore.probabl.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skore.probabl.ai/stable/install.html
- group: company
  title: ''
  type: Blog
  url: https://blog.probabl.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/probabl-ai
- group: operate
  title: ''
  type: Support
  url: https://discord.probabl.ai/
- group: operate
  title: ''
  type: Contact
  url: https://www.probabl.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.probabl.ai/legal/skore-eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probabl.ai/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.probabl.ai/
- group: design
  href: https://artifacts.apis.io/probabl/lifecycle/probabl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/probabl-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/probabl/changelog/probabl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/probabl-changelog.yml
- group: build
  href: https://artifacts.apis.io/probabl/packages/probabl-packages.yml
  title: ''
  type: Packages
  url: packages/probabl-packages.yml
- group: build
  href: https://artifacts.apis.io/probabl/packages/probabl-packages.yml
  title: ''
  type: SDKs
  url: packages/probabl-packages.yml
- group: build
  href: https://artifacts.apis.io/probabl/cli/probabl-cli.yml
  title: ''
  type: CLI
  url: cli/probabl-cli.yml
- group: agent
  href: https://artifacts.apis.io/probabl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/probabl/mcp/probabl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/probabl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/probabl/llms/probabl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/probabl-llms.txt
- group: auth
  href: https://artifacts.apis.io/probabl/security/probabl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/probabl-domain-security.yml
- group: build
  href: https://artifacts.apis.io/probabl/mcp/probabl-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/probabl-tool-crosswalk.yml
- group: start
  title: ''
  type: Login
  url: https://skore.probabl.ai/
- group: commercial
  href: https://artifacts.apis.io/probabl/terms/probabl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/probabl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/probabl/privacy/probabl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/probabl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/probabl/eligibility/probabl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/probabl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/probabl/ai-preferences/probabl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/probabl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/probabl/data-license/probabl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/probabl-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/probabl-ai/skore-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/probabl-ai/skope
created: '2026-08-17'
description: 'Probabl (styled ":probabl.") is the French, Inria-spun-out company behind scikit-learn — "the Tabular AI company by the creators of scikit-learn" — founded in 2023 to develop, maintain and commercially sustain the open-source Python data-science stack (scikit-learn, skrub, skore). Its commercial product is Skore: an open-source Python library (`skore`) that turns model training into structured, auditable artifacts — estimator reports, cross-validation reports, comparison reports, data and metric diagnostics — plus Skore Hub, a hosted collaboration platform where teams push, compare and track those artifacts across workspaces and projects. Skore Hub exposes a public REST API (Skore Hub, OpenAPI 3.1.0, 67 operations) covering identity/OAuth, workspaces, members and API keys, projects, estimator/cross-validation/comparison reports, artifacts, project goals, and OpenAI/Anthropic-compatible agent endpoints. Probabl also publishes a first-party Agent Skills package (probabl-skills,
  BSD-3-Clause) of 14 data-science skills for coding agents such as Claude Code and Cursor, a `skore` CLI, training via Skolar, and the Scikit-learn Central ecosystem explorer.'
finops:
- has_sources: true
  method: derived
  name: Probabl Finops
  primary_unit: ''
  service_category: ''
  slug: probabl-finops
  template: true
image: https://avatars.githubusercontent.com/u/135336812?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at api.skore.probabl.ai requiring an API key.
  name: Probabl MCP Server
  slug: probabl-mcp-yml
modified: '2026-10-06'
name: Probabl
nav: Providers
network: true
overview: 'Probabl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Anthropic Compatible Agent API, Health API, Identity API, and 5 more. Tagged areas include Company, Open Source, Machine Learning, Data Science, and Scikit Learn.


  The Probabl catalog on APIs.io includes 1 Spectral governance ruleset.


  Probabl''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, CLI, and 27 more developer resources.'
plans:
- name: Probabl Plans Pricing
  plan_count: 0
  slug: probabl-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Probabl Rate Limits
  slug: probabl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Probabl API Rules
  rule_count: 46
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 11
  slug: probabl-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.67
  coverage:
    artifact_dirs: 40
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 72.1
    discoverability: 68.3
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 47.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/probabl/probabl-2026-09-02T152057.png
security:
- kind: authentication
  name: Probabl Authentication
  slug: probabl-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Probabl Domain Security
  slug: probabl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 14
skills:
- name: audit-ml-pipeline
  slug: probabl-audit-ml-pipeline
  url: https://artifacts.apis.io/probabl/skills/probabl-audit-ml-pipeline.md
- name: build-ml-pipeline
  slug: probabl-build-ml-pipeline
  url: https://artifacts.apis.io/probabl/skills/probabl-build-ml-pipeline.md
- name: data-science-python-stack
  slug: probabl-data-science-python-stack
  url: https://artifacts.apis.io/probabl/skills/probabl-data-science-python-stack.md
- name: evaluate-ml-pipeline
  slug: probabl-evaluate-ml-pipeline
  url: https://artifacts.apis.io/probabl/skills/probabl-evaluate-ml-pipeline.md
- name: explore-ml-data
  slug: probabl-explore-ml-data
  url: https://artifacts.apis.io/probabl/skills/probabl-explore-ml-data.md
- name: iterate-from-skore
  slug: probabl-iterate-from-skore
  url: https://artifacts.apis.io/probabl/skills/probabl-iterate-from-skore.md
- name: iterate-from-user
  slug: probabl-iterate-from-user
  url: https://artifacts.apis.io/probabl/skills/probabl-iterate-from-user.md
- name: iterate-ml-experiment
  slug: probabl-iterate-ml-experiment
  url: https://artifacts.apis.io/probabl/skills/probabl-iterate-ml-experiment.md
- name: organize-ml-workspace
  slug: probabl-organize-ml-workspace
  url: https://artifacts.apis.io/probabl/skills/probabl-organize-ml-workspace.md
- name: python-api
  slug: probabl-python-api
  url: https://artifacts.apis.io/probabl/skills/probabl-python-api.md
- name: python-code-style
  slug: probabl-python-code-style
  url: https://artifacts.apis.io/probabl/skills/probabl-python-code-style.md
- name: python-env-manager
  slug: probabl-python-env-manager
  url: https://artifacts.apis.io/probabl/skills/probabl-python-env-manager.md
- name: smoke-test-ml-pipeline
  slug: probabl-smoke-test-ml-pipeline
  url: https://artifacts.apis.io/probabl/skills/probabl-smoke-test-ml-pipeline.md
- name: test-ml-pipeline
  slug: probabl-test-ml-pipeline
  url: https://artifacts.apis.io/probabl/skills/probabl-test-ml-pipeline.md
slug: probabl
tags:
- Company
- Open Source
- Machine Learning
- Data Science
- Scikit Learn
- MLOps
- Model Evaluation
- Experiment Tracking
- Agent Skills
- Artificial Intelligence
- Python
- France
website: https://probabl.ai/
---
