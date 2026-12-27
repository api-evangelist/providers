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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 5
  name: Cloud World Model Agentic Access
  operation_count: 131
  slug: cloudworldmodel-ai-agentic-access
  summary_line: 131 operations · 67 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: The AI Jobs API from Cloud World Model — 3 operation(s) for ai jobs.
  name: Cloud World Model AI Jobs API
  slug: cloudworldmodel-ai-ai-jobs-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: 'Bootstrap and self-service path for obtaining API keys without direct database access. ## Onboarding Flow for External Clients (e.g. Canvas Cloud AI) 1. **Platform operator** runs the bootstrap script'
  name: Cloud World Model API Key Self-Service API
  slug: cloudworldmodel-ai-api-key-self-service-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Manage API keys for authentication
  name: Cloud World Model API Keys API
  slug: cloudworldmodel-ai-api-keys-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: The Benchmark Calibration API from Cloud World Model — 7 operation(s) for benchmark calibration.
  name: Cloud World Model Benchmark Calibration API
  slug: cloudworldmodel-ai-benchmark-calibration-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Billing API from Cloud World Model — 3 operation(s) for billing.
  name: Cloud World Model Billing API
  slug: cloudworldmodel-ai-billing-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: Test infrastructure resilience by injecting failures and analyzing recovery
  name: Cloud World Model Chaos Engineering API
  slug: cloudworldmodel-ai-chaos-engineering-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Provision cloud simulations and RL training environments. Free tier — no x402 payment required.
  name: Cloud World Model Create API
  slug: cloudworldmodel-ai-create-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: Browse available simulation templates and retrieve x402 pricing before creating anything. No authentication required.
  name: Cloud World Model Discover API
  slug: cloudworldmodel-ai-discover-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: Machine-readable description of the simulator for AI agents and onboarding tooling
  name: Cloud World Model Discovery API
  slug: cloudworldmodel-ai-discovery-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: Drive simulations forward one step, run RL training loops, and inject chaos scenarios. x402 micro-payment required for most operations.
  name: Cloud World Model Execute API
  slug: cloudworldmodel-ai-execute-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: The GitHub Marketplace API from Cloud World Model — 1 operation(s) for github marketplace.
  name: Cloud World Model GitHub Marketplace API
  slug: cloudworldmodel-ai-github-marketplace-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Automated infrastructure analysis and optimization
  name: Cloud World Model Infrastructure Optimization API
  slug: cloudworldmodel-ai-infrastructure-optimization-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: The Multi-Cloud API from Cloud World Model — 1 operation(s) for multi-cloud.
  name: Cloud World Model Multi Cloud API
  slug: cloudworldmodel-ai-multi-cloud-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Explore and compare multi-cloud deployment strategies for optimal cost, performance, and vendor independence
  name: Cloud World Model Multi-Cloud Strategy API
  slug: cloudworldmodel-ai-multi-cloud-strategy-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 1
  description: Submit async infrastructure optimization jobs, validate traffic forecasts, tune autoscaling thresholds, and compare multi-cloud strategies. x402 micro-payment required.
  name: Cloud World Model Optimize & Predict API
  slug: cloudworldmodel-ai-optimize-predict-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Test infrastructure against traffic forecasts and optimize autoscaling thresholds
  name: Cloud World Model Predictive Scaling API
  slug: cloudworldmodel-ai-predictive-scaling-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 0
  description: Cloud provider pricing history and trends
  name: Cloud World Model Pricing History API
  slug: cloudworldmodel-ai-pricing-history-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: 'Manage reinforcement learning training environments. ## DigitalOcean RL Quickstart This walkthrough shows the complete episode lifecycle for a **DigitalOcean** simulation: **create → reset → step → ob'
  name: Cloud World Model RL Environments API
  slug: cloudworldmodel-ai-rl-environments-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Browse pre-built infrastructure scenario templates
  name: Cloud World Model Scenarios API
  slug: cloudworldmodel-ai-scenarios-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  conformant_ops: 3
  description: The Simulation Fidelity API from Cloud World Model — 4 operation(s) for simulation fidelity.
  name: Cloud World Model Simulation Fidelity API
  slug: cloudworldmodel-ai-simulation-fidelity-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Create and manage cloud infrastructure simulations
  name: Cloud World Model Simulations API
  slug: cloudworldmodel-ai-simulations-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: The Teams API from Cloud World Model — 1 operation(s) for teams.
  name: Cloud World Model Teams API
  slug: cloudworldmodel-ai-teams-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: Get AI-generated natural-language explanations, optimization suggestions, and step-by-step troubleshooting for the current simulation state. x402 micro-payment required.
  name: Cloud World Model Understand API
  slug: cloudworldmodel-ai-understand-api
- baseURL: https://www.cloudworldmodel.ai/api
  baseurl_source: declared
  description: The Wallet Auth API from Cloud World Model — 4 operation(s) for wallet auth.
  name: Cloud World Model Wallet Auth API
  slug: cloudworldmodel-ai-wallet-auth-api
artifact_total: 65
asyncapis:
- description: ''
  name: Cloudworldmodel Ai Webhooks
  slug: cloudworldmodel-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cloudworldmodel-ai/capabilities/cloudworldmodel-ai-capability-edges.yml
  title: Cloud World Model Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudworldmodel-ai-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/cloudworldmodel-ai/integrations/cloudworldmodel-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudworldmodel-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudworldmodel-ai/agentic-access/cloudworldmodel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudworldmodel-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cloudworldmodel-ai/rate-limits/cloudworldmodel-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudworldmodel-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudworldmodel-ai/plans/cloudworldmodel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudworldmodel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/rules/cloudworldmodel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudworldmodel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/json-ld/cloudworldmodel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudworldmodel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/vocabulary/cloudworldmodel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudworldmodel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudworldmodel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/asyncapi/cloudworldmodel-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudworldmodel-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/data-model/cloudworldmodel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudworldmodel-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/conventions/cloudworldmodel-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cloudworldmodel-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/conventions/cloudworldmodel-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudworldmodel-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/cloudworldmodel-ai/sandbox/cloudworldmodel-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cloudworldmodel-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/lifecycle/cloudworldmodel-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudworldmodel-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/errors/cloudworldmodel-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudworldmodel-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/errors/cloudworldmodel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudworldmodel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudworldmodel-ai/conformance/cloudworldmodel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudworldmodel-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloudworldmodel-ai/overlays/cloudworldmodel-ai-agent-x402-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudworldmodel-ai-agent-x402-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudworldmodel-ai/llms/cloudworldmodel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudworldmodel-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/cloudworldmodel-ai/mcp/cloudworldmodel-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudworldmodel-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudworldmodel-ai/mcp/cloudworldmodel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudworldmodel-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/cloudworldmodel-ai/hosts/cloudworldmodel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudworldmodel-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cloudworldmodel-ai/authentication/cloudworldmodel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudworldmodel-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudworldmodel-ai/security/cloudworldmodel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudworldmodel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudworldmodel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cloudworldmodel.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.cloudworldmodel.ai/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cloudworldmodel.ai/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.cloudworldmodel.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudworldmodel.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/canvascloudai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudworldmodel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudworldmodel.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/cloudworldmodel-ai/terms/cloudworldmodel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudworldmodel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudworldmodel-ai/privacy/cloudworldmodel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudworldmodel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudworldmodel-ai/eligibility/cloudworldmodel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudworldmodel-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudworldmodel-ai/ai-preferences/cloudworldmodel-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudworldmodel-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudworldmodel-ai/data-license/cloudworldmodel-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudworldmodel-ai-data-license.yml
created: '2026-11-04'
description: Cloud World Model (CWM), built by Canvas Cloud AI, is a pre-provision multi-cloud simulation platform for infrastructure teams and AI agents. It estimates what an infrastructure change (Terraform, Helm, Kubernetes, or a new design) does to cost per hour, latency, error rate, and resilience across AWS, GCP, Azure, OCI, and DigitalOcean before anything is deployed. It offers a REST API, a hosted Streamable HTTP MCP server at https://www.cloudworldmodel.ai/mcp, RL training environments, simulated failure (chaos) experiments, and a GitHub App that posts simulation reports on infrastructure pull requests.
image: https://www.cloudworldmodel.ai/og-home.png
json_schemas:
- name: ApiKeyCreatedResponse
  property_count: 9
  slug: cloudworldmodel-ai-api-key-created-response
- name: AutoscalingConfig
  property_count: 12
  slug: cloudworldmodel-ai-autoscaling-config
- name: BatchChaosJob
  property_count: 22
  slug: cloudworldmodel-ai-batch-chaos-job
- name: ChaosInjectionConfig
  property_count: 5
  slug: cloudworldmodel-ai-chaos-injection-config
- name: ChaosScenario
  property_count: 5
  slug: cloudworldmodel-ai-chaos-scenario
- name: GenericShapeInventory
  property_count: 3
  slug: cloudworldmodel-ai-generic-shape-inventory
- name: HybridDecision
  property_count: 16
  slug: cloudworldmodel-ai-hybrid-decision
- name: PreProvisionFinalizeRequest
  property_count: 4
  slug: cloudworldmodel-ai-pre-provision-finalize-request
- name: PreProvisionVerdict
  property_count: 6
  slug: cloudworldmodel-ai-pre-provision-verdict
- name: PredictionEvidence
  property_count: 17
  slug: cloudworldmodel-ai-prediction-evidence
- name: PredictionRecommendation
  property_count: 8
  slug: cloudworldmodel-ai-prediction-recommendation
- name: ProviderApiSchedulerResult
  property_count: 16
  slug: cloudworldmodel-ai-provider-api-scheduler-result
- name: RegistrationTokenCreatedResponse
  property_count: 9
  slug: cloudworldmodel-ai-registration-token-created-response
- name: RegistrationTokenSummary
  property_count: 11
  slug: cloudworldmodel-ai-registration-token-summary
- name: ResilienceScore
  property_count: 5
  slug: cloudworldmodel-ai-resilience-score
- name: Resource
  property_count: 28
  slug: cloudworldmodel-ai-resource
- name: RLMetrics
  property_count: 10
  slug: cloudworldmodel-ai-rlmetrics
- name: Scenario
  property_count: 19
  slug: cloudworldmodel-ai-scenario
- name: SimulationCostAssumptions
  property_count: 5
  slug: cloudworldmodel-ai-simulation-cost-assumptions
- name: Strategy
  property_count: 11
  slug: cloudworldmodel-ai-strategy
- name: ThresholdTestResult
  property_count: 8
  slug: cloudworldmodel-ai-threshold-test-result
- name: TrafficForecast
  property_count: 5
  slug: cloudworldmodel-ai-traffic-forecast
- name: TypicalAccuracyHoldout
  property_count: 14
  slug: cloudworldmodel-ai-typical-accuracy-holdout
- name: ValidationResult
  property_count: 6
  slug: cloudworldmodel-ai-validation-result
- name: Vulnerability
  property_count: 9
  slug: cloudworldmodel-ai-vulnerability
- name: WorkloadProfile
  property_count: 10
  slug: cloudworldmodel-ai-workload-profile
- name: X402SettlementResolution
  property_count: 9
  slug: cloudworldmodel-ai-x402-settlement-resolution
jsonld:
- class_count: 120
  name: Cloudworldmodel Ai Context
  property_count: 794
  slug: cloudworldmodel-ai-context
layout: provider
mcp_servers:
- description: Hosted Streamable HTTP MCP server for Cloud World Model (Canvas Cloud AI). Keyless sessions expose 9 demo tools; an API key sent as x-api-key unlocks the authenticated tool set (documented as 67 tools
  name: Cloud World Model MCP Server
  slug: cloud-world-model-mcp-server
modified: '2026-11-04'
name: Cloud World Model
nav: Providers
network: true
overview: 'Cloud World Model publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including AI Jobs API, API Key Self-Service API, API Keys API, and 21 more. Tagged areas include Company, Cloud Simulation, Multi-Cloud, Cloud Cost, and Infrastructure.


  The Cloud World Model catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cloud World Model''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Cloud World Model Plans Pricing
  plan_count: 4
  slug: cloudworldmodel-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Cloud World Model Rate Limits
  slug: cloudworldmodel-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cloud World Model API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 20
  slug: cloudworldmodel-ai-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.1
  coverage:
    artifact_dirs: 37
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cloud World Model Authentication
  slug: cloudworldmodel-ai-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Cloud World Model Domain Security
  slug: cloudworldmodel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: explore-multi-cloud
  slug: cloudworldmodel-ai-explore-multi-cloud
  url: https://artifacts.apis.io/cloudworldmodel-ai/skills/cloudworldmodel-ai-explore-multi-cloud.md
- name: run-chaos-experiment
  slug: cloudworldmodel-ai-run-chaos-experiment
  url: https://artifacts.apis.io/cloudworldmodel-ai/skills/cloudworldmodel-ai-run-chaos-experiment.md
- name: run-long-simulation-job
  slug: cloudworldmodel-ai-run-long-simulation-job
  url: https://artifacts.apis.io/cloudworldmodel-ai/skills/cloudworldmodel-ai-run-long-simulation-job.md
- name: simulate-infrastructure-change
  slug: cloudworldmodel-ai-simulate-infrastructure-change
  url: https://artifacts.apis.io/cloudworldmodel-ai/skills/cloudworldmodel-ai-simulate-infrastructure-change.md
- name: train-rl-agent
  slug: cloudworldmodel-ai-train-rl-agent
  url: https://artifacts.apis.io/cloudworldmodel-ai/skills/cloudworldmodel-ai-train-rl-agent.md
slug: cloudworldmodel-ai
tags:
- Company
- Cloud Simulation
- Multi-Cloud
- Cloud Cost
- Infrastructure
- AI Agents
- MCP
- Chaos Engineering
- Reinforcement Learning
website: https://www.cloudworldmodel.ai/
---
