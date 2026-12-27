---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Vellum AI Agentic Access
  operation_count: 59
  slug: vellum-agentic-access
  summary_line: 59 operations · 30 acting
api_count: 1
apis:
- description: 'The Vellum REST API exposes prompts, workflows, evaluations, datasets, document indexes, deployments, and execution endpoints so developers can run versioned LLM pipelines from their own backends and '
  name: Vellum LLM Platform API
  slug: llm-platform
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_deployments API from Vellum AI — 7 operation(s) for subpackage_deployments.
  name: Vellum AI Subpackage Deployments API
  slug: vellum-subpackage-deployments-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_documentIndexes API from Vellum AI — 3 operation(s) for subpackage_documentindexes.
  name: Vellum AI Subpackage Document Indexes API
  slug: vellum-subpackage-documentindexes-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_documents API from Vellum AI — 3 operation(s) for subpackage_documents.
  name: Vellum AI Subpackage Documents API
  slug: vellum-subpackage-documents-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_events API from Vellum AI — 1 operation(s) for subpackage_events.
  name: Vellum AI Subpackage Events API
  slug: vellum-subpackage-events-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_folderEntities API from Vellum AI — 2 operation(s) for subpackage_folderentities.
  name: Vellum AI Subpackage Folder Entities API
  slug: vellum-subpackage-folderentities-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_sandboxes API from Vellum AI — 3 operation(s) for subpackage_sandboxes.
  name: Vellum AI Subpackage Sandboxes API
  slug: vellum-subpackage-sandboxes-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_testSuiteRuns API from Vellum AI — 3 operation(s) for subpackage_testsuiteruns.
  name: Vellum AI Subpackage Test Suite Runs API
  slug: vellum-subpackage-testsuiteruns-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_testSuites API from Vellum AI — 3 operation(s) for subpackage_testsuites.
  name: Vellum AI Subpackage Test Suites API
  slug: vellum-subpackage-testsuites-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_uploadedFiles API from Vellum AI — 1 operation(s) for subpackage_uploadedfiles.
  name: Vellum AI Subpackage Uploaded Files API
  slug: vellum-subpackage-uploadedfiles-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_workflowDeployments API from Vellum AI — 10 operation(s) for subpackage_workflowdeployments.
  name: Vellum AI Subpackage Workflow Deployments API
  slug: vellum-subpackage-workflowdeployments-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_workflowExecutions API from Vellum AI — 1 operation(s) for subpackage_workflowexecutions.
  name: Vellum AI Subpackage Workflow Executions API
  slug: vellum-subpackage-workflowexecutions-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_workflows API from Vellum AI — 1 operation(s) for subpackage_workflows.
  name: Vellum AI Subpackage Workflows API
  slug: vellum-subpackage-workflows-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_workflowSandboxes API from Vellum AI — 1 operation(s) for subpackage_workflowsandboxes.
  name: Vellum AI Subpackage Workflow Sandboxes API
  slug: vellum-subpackage-workflowsandboxes-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The subpackage_workspaceSecrets API from Vellum AI — 1 operation(s) for subpackage_workspacesecrets.
  name: Vellum AI Subpackage Workspace Secrets API
  slug: vellum-subpackage-workspacesecrets-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Execute Prompt API from Vellum AI — 1 operation(s) for execute prompt.
  name: Vellum AI Execute Prompt API
  slug: vellum-execute-prompt-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Execute Prompt Stream API from Vellum AI — 1 operation(s) for execute prompt stream.
  name: Vellum AI Execute Prompt Stream API
  slug: vellum-execute-prompt-stream-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Execute Workflow API from Vellum AI — 1 operation(s) for execute workflow.
  name: Vellum AI Execute Workflow API
  slug: vellum-execute-workflow-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Execute Workflow Async API from Vellum AI — 1 operation(s) for execute workflow async.
  name: Vellum AI Execute Workflow Async API
  slug: vellum-execute-workflow-async-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Execute Workflow Stream API from Vellum AI — 1 operation(s) for execute workflow stream.
  name: Vellum AI Execute Workflow Stream API
  slug: vellum-execute-workflow-stream-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Search API from Vellum AI — 1 operation(s) for search.
  name: Vellum AI Search API
  slug: vellum-search-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Submit Completion Actuals API from Vellum AI — 1 operation(s) for submit completion actuals.
  name: Vellum AI Submit Completion Actuals API
  slug: vellum-submit-completion-actuals-api
- baseURL: https://api.vellum.ai
  baseurl_source: declared
  description: The Submit Workflow Execution Actuals API from Vellum AI — 1 operation(s) for submit workflow execution actuals.
  name: Vellum AI Submit Workflow Execution Actuals API
  slug: vellum-submit-workflow-execution-actuals-api
artifact_total: 47
collections:
- collection_type: open
  name: Client SDK  API
  slug: open-vellum-default-api
- collection_type: open
  name: Client SDK subpackage_deployments API
  slug: open-vellum-subpackage-deployments-api
- collection_type: open
  name: Client SDK subpackage_documentIndexes API
  slug: open-vellum-subpackage-documentindexes-api
- collection_type: open
  name: Client SDK subpackage_documents API
  slug: open-vellum-subpackage-documents-api
- collection_type: open
  name: Client SDK subpackage_events API
  slug: open-vellum-subpackage-events-api
- collection_type: open
  name: Client SDK subpackage_folderEntities API
  slug: open-vellum-subpackage-folderentities-api
- collection_type: open
  name: Client SDK subpackage_sandboxes API
  slug: open-vellum-subpackage-sandboxes-api
- collection_type: open
  name: Client SDK subpackage_testSuiteRuns API
  slug: open-vellum-subpackage-testsuiteruns-api
- collection_type: open
  name: Client SDK subpackage_testSuites API
  slug: open-vellum-subpackage-testsuites-api
- collection_type: open
  name: Client SDK subpackage_uploadedFiles API
  slug: open-vellum-subpackage-uploadedfiles-api
- collection_type: open
  name: Client SDK subpackage_workflowDeployments API
  slug: open-vellum-subpackage-workflowdeployments-api
- collection_type: open
  name: Client SDK subpackage_workflowExecutions API
  slug: open-vellum-subpackage-workflowexecutions-api
- collection_type: open
  name: Client SDK subpackage_workflows API
  slug: open-vellum-subpackage-workflows-api
- collection_type: open
  name: Client SDK subpackage_workflowSandboxes API
  slug: open-vellum-subpackage-workflowsandboxes-api
- collection_type: open
  name: Client SDK subpackage_workspaceSecrets API
  slug: open-vellum-subpackage-workspacesecrets-api
- collection_type: open
  name: Client SDK
  slug: open-vellum
common:
- group: commercial
  href: https://artifacts.apis.io/vellum/plans/vellum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vellum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vellum/rate-limits/vellum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vellum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vellum/finops/vellum-finops.yml
  title: ''
  type: FinOps
  url: finops/vellum-finops.yml
- group: other
  href: https://artifacts.apis.io/vellum/capabilities/vellum-capability-edges.yml
  title: Vellum AI Business Capability Map
  type: CapabilityMap
  url: capabilities/vellum-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vellum/agentic-access/vellum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vellum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vellum/security/vellum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vellum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vellum/authentication/vellum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vellum-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.vellum.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vellum.ai
- group: company
  title: ''
  type: Blog
  url: https://www.vellum.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vellum-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vellum.ai/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.vellum.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.vellum.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vellum.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vellum.ai/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/vellum_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vellum-ai
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.vellum.ai/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/vellum-assistant
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/threadkeeper
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/admin-copilot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/runway-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/agent-hq
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/agent-wrapped
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/originkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/llm-cost-optimizer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/vellum-board-game-rules
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/pr-manager
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/cofounder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/meet-join
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/fitness-companion
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/reading-pal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/writing-coach
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/SMS
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/natural
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/meeting-bot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/octolens
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/tariff-estimator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/battleship
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/vellum-client-qa
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/brex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/kitchen-companion
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/tennis-companion
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/motion-design
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/mahjong-scorer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/qbo-operating
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/qbo-connector
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/plant-doctor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vellum-ai/marketing-expert
created: '2026-05-23'
description: 'Vellum AI is an LLM development platform that helps product and engineering teams build, evaluate, deploy, and monitor LLM-powered applications. The platform centers on prompt engineering, a visual Workflows builder for agentic and multi-step pipelines, evaluation suites with dataset management, retrieval-augmented generation, and production observability with logs, traces, and metrics. Target customers are AI product teams at startups and enterprises that need version control, collaboration, and vendor-neutral access across OpenAI, Anthropic, Google, Mistral, and open models. Vellum exposes a REST API plus Python and TypeScript SDKs, runs in cloud and self-hosted deployments, and offers tiered pricing for Pro/Business/Enterprise. Note: as of 2026 the vellum.ai marketing surface has been refocused on a personal AI assistant product; the developer platform documented here remains the LLM application stack.'
finops:
- has_sources: false
  method: generated
  name: Vellum AI Finops
  primary_unit: ''
  service_category: API
  slug: vellum-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vellum.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.vellum.ai over HTTP; 1 tool listed.
  name: Vellum AI MCP Server
  slug: vellum
modified: '2026-05-23'
name: Vellum AI
nav: Providers
network: true
overview: 'Vellum AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Subpackage Deployments API, Subpackage Document Indexes API, Subpackage Documents API, and 20 more. Tagged areas include LLM Platform, Prompt Engineering, Workflows, Evaluation, and LLMOps.


  The Vellum AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Vellum AI''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 45 more developer resources.'
plans:
- name: Vellum AI Plans Pricing
  plan_count: 1
  slug: vellum-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Vellum AI Rate Limits
  slug: vellum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Vellum AI API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 8
  slug: vellum-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 59.6
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/vellum/vellum-2026-06-20T200908.png
security:
- kind: authentication
  name: Vellum AI Authentication
  slug: vellum-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vellum AI Domain Security
  slug: vellum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vellum
tags:
- LLM Platform
- Prompt Engineering
- Workflows
- Evaluation
- LLMOps
- RAG
- Observability
- Datasets
- Deployment
- Multi-Provider
- Agent Builder
- Self-Hosted
website: https://www.vellum.ai
---
