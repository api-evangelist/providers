---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The Promptfoo CLI is the primary entry point for running prompt and model evaluations from the command line or CI. It is installable via npm, Homebrew, pip, or npx and reads a YAML configuration to fa
  name: Promptfoo CLI
  slug: promptfoo-cli
- description: The Promptfoo Node.js package exposes the same evaluation engine programmatically so developers can embed evaluations, assertions, and dataset runs directly into JavaScript and TypeScript applications
  name: Promptfoo Node.js Library
  slug: promptfoo-library
- description: Promptfoo Red Team generates adversarial test cases against LLM applications targeting prompt injection, jailbreaks, PII leakage, bias, and other OWASP LLM Top 10 categories. Runs from the CLI and pro
  name: Promptfoo Red Team
  slug: promptfoo-red-team
- description: Promptfoo Enterprise is the commercial SaaS at promptfoo.app providing centralized evaluation history, shared red team findings, remediation reports, role-based access control, SSO, and team-wide gove
  name: Promptfoo Enterprise
  slug: promptfoo-enterprise
- description: MCP Proxy is Promptfoo's security gateway for Model Context Protocol traffic, inspecting tool calls and responses flowing between agents and MCP servers to enforce policies and surface adversarial act
  name: Promptfoo MCP Proxy
  slug: promptfoo-mcp-proxy
- description: Promptfoo Code Scanning analyzes source code in IDEs and CI pipelines to find LLM-related vulnerabilities including unsafe prompt construction, missing guardrails, and risky tool usage in agent code.
  name: Promptfoo Code Scanning
  slug: promptfoo-code-scanning
artifact_total: 33
common:
- group: commercial
  href: https://artifacts.apis.io/promptfoo/plans/promptfoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptfoo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/promptfoo/rate-limits/promptfoo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/promptfoo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/promptfoo/finops/promptfoo-finops.yml
  title: ''
  type: FinOps
  url: finops/promptfoo-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/promptfoo/promptfoo/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/promptfoo/promptfoo/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/promptfoo/promptfoo/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/promptfoo/promptfoo/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/promptfoo/security/promptfoo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/promptfoo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/promptfoo/security/promptfoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptfoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptfoo.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.promptfoo.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.promptfoo.dev/docs/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.promptfoo.dev/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.promptfoo.dev/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptfoo.dev/pricing/
- group: start
  title: ''
  type: Login
  url: https://promptfoo.app/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/promptfoo/promptfoo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/promptfoo/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/promptfoo
- group: operate
  title: ''
  type: Contact
  url: https://www.promptfoo.dev/contact/
- group: commercial
  title: ''
  type: License
  url: https://github.com/promptfoo/promptfoo/blob/main/LICENSE
- group: start
  title: ''
  type: Portal
  url: https://www.promptfoo.dev
- group: operate
  title: ''
  type: StatusPage
  url: https://status.promptfoo.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/promptfoo
- group: build
  title: promptfoo (CLI + library)
  type: SourceCode
  url: https://github.com/promptfoo/promptfoo
- group: build
  title: Python wrapper for the promptfoo CLI
  type: SDKs
  url: https://github.com/promptfoo/promptfoo-python
- group: build
  title: Promptfoo GitHub Action
  type: Tools
  url: https://github.com/promptfoo/promptfoo-action
- group: build
  title: example-app (industry/model/security demo app)
  type: CodeExamples
  url: https://github.com/promptfoo/example-app
- group: build
  title: js-rouge (ROUGE summarization metric)
  type: Library
  url: https://github.com/promptfoo/js-rouge
- group: build
  title: npm — promptfoo
  type: Package
  url: https://www.npmjs.com/package/promptfoo
- group: other
  title: Helm chart for self-hosted Promptfoo
  type: HelmChart
  url: https://github.com/promptfoo/promptfoo/tree/main/helm/chart/promptfoo
- group: operate
  title: Discord community
  type: Forums
  url: https://discord.gg/promptfoo
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/promptfoo
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/promptfoo/promptfoo/releases
created: '2026-05-23'
description: Promptfoo is an open-source LLM evaluation and red-teaming framework distributed as a TypeScript CLI and Node.js library under the MIT license. Developers use it to evaluate prompts, models, and RAG pipelines side by side, run automated red team attacks against LLM applications, scan code for LLM vulnerabilities in IDE and CI, and proxy Model Context Protocol traffic. Promptfoo also operates a commercial Enterprise platform at promptfoo.app for teams that need centralized governance, remediation reports, and shared evaluation history.
features:
- description: Compare prompts and models across providers with assertion-based scoring.
  name: Side-by-Side Evaluation
- description: Automated adversarial test generation across prompt injection, jailbreaks, PII, bias, and more.
  name: Red Teaming
- description: Evaluate retrieval-augmented generation pipelines for accuracy, faithfulness, and groundedness.
  name: RAG Evaluation
- description: Run evaluations on every pull request with exit-code-driven gating.
  name: CI/CD Integration
- description: Inspect evaluation runs and diffs in a local browser UI without sending data to a third party.
  name: Local Web Viewer
- description: Inspect and govern Model Context Protocol traffic between agents and tool servers.
  name: MCP Proxy
- description: Static analysis of LLM application code in IDEs and CI to surface risky patterns.
  name: Code Scanning
- description: Open source CLI and library run locally with no telemetry to Promptfoo required.
  name: Self-Hosting
finops:
- has_sources: false
  method: generated
  name: Promptfoo Finops
  primary_unit: ''
  service_category: API
  slug: promptfoo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/promptfoo.png
integrations:
- description: Native provider for OpenAI Chat Completions, Assistants, and Responses APIs.
  name: OpenAI
- description: Native provider for Anthropic Claude models.
  name: Anthropic
- description: Provider for Azure-hosted OpenAI deployments.
  name: Azure OpenAI
- description: Provider for Anthropic, Meta, Mistral, and other models on Bedrock.
  name: AWS Bedrock
- description: Provider for Gemini and other models on Vertex.
  name: Google Vertex AI
- description: Provider for locally hosted open source models via Ollama.
  name: Ollama
- description: Evaluate LangChain chains and agents through custom providers.
  name: LangChain
- description: Run promptfoo evaluations in CI on every pull request.
  name: GitHub Actions
- description: MCP Proxy and MCP provider support for agentic workflows.
  name: Model Context Protocol
layout: provider
modified: '2026-08-08'
name: Promptfoo
nav: Providers
network: true
overview: 'Promptfoo is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include LLM Evaluation, Red Teaming, AI Security, Guardrails, and Open Source.


  Promptfoo''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, developer portal, tooling, and 27 more developer resources.'
plans:
- name: Promptfoo Plans Pricing
  plan_count: 1
  slug: promptfoo-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Promptfoo Rate Limits
  slug: promptfoo-rate-limits
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 6.96
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 100.0
  previous_composite: 36.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promptfoo/promptfoo-2026-06-20T192156.png
security:
- kind: domain-security
  name: Promptfoo Domain Security
  slug: promptfoo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Promptfoo Trust Center
  slug: promptfoo-trust-center
  summary_line: SOC 2, ISO 27001
slug: promptfoo
tags:
- LLM Evaluation
- Red Teaming
- AI Security
- Guardrails
- Open Source
- CLI
- Developer Tools
use_cases:
- description: Compare prompt variants against datasets to choose the best-performing version.
  name: Prompt Iteration
- description: Benchmark candidate models across providers before committing to one in production.
  name: Model Selection
- description: Evaluate chunking, retrieval, and generation choices in RAG systems.
  name: RAG Quality Assurance
- description: Probe pre-production LLM applications for adversarial failure modes.
  name: AI Red Teaming
- description: Wire evaluations and red team scans into CI so regressions block deploys.
  name: Continuous LLM Testing
website: https://www.promptfoo.dev/
---
