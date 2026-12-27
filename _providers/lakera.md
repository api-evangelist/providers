---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Lakera Agentic Access
  operation_count: 14
  slug: lakera-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- description: 'Lakera Guard is a low-latency screening API that inspects text content sent to or from LLMs and flags threats including prompt injection, jailbreaks, PII, profanity, and policy violations. The /guard '
  name: Lakera Guard
  slug: lakera-guard
- description: Lakera Red is an automated red teaming product that probes GenAI applications for jailbreaks, prompt injection, data leakage, and other adversarial failures, then produces a risk-based remediation rep
  name: Lakera Red
  slug: lakera-red
- description: Gandalf is Lakera's free interactive game that teaches prompt injection by challenging players to extract a secret from an LLM across progressively harder defenses. It has become a primary research an
  name: Gandalf
  slug: gandalf
- baseURL: https://platform.lakera.ai/api
  baseurl_source: spec
  description: Policy validation (self-hosted)
  name: Lakera Policies API
  slug: lakera-policies-api
- baseURL: https://platform.lakera.ai/api
  baseurl_source: spec
  description: The analytics API from Lakera — 1 operation(s) for analytics.
  name: Lakera Analytics API
  slug: lakera-analytics-api
- baseURL: https://platform.lakera.ai/api
  baseurl_source: spec
  description: The logs API from Lakera — 1 operation(s) for logs.
  name: Lakera Logs API
  slug: lakera-logs-api
- baseURL: https://platform.lakera.ai/api
  baseurl_source: spec
  description: The projects API from Lakera — 2 operation(s) for projects.
  name: Lakera Projects API
  slug: lakera-projects-api
artifact_total: 51
collections:
- collection_type: open
  name: Lakera Guard API
  slug: open-lakera-guard-api
- collection_type: open
  name: Lakera Guard Health API
  slug: open-lakera-health-api
- collection_type: open
  name: Lakera Guard Policies API
  slug: open-lakera-policies-api
- collection_type: open
  name: Lakera Guard API
  slug: open-lakera
common:
- group: agent
  href: https://artifacts.apis.io/lakera/mcp/lakera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lakera-mcp.yml
- group: design
  href: https://artifacts.apis.io/lakera/rules/lakera-rules.yml
  title: ''
  type: Spectral
  url: rules/lakera-rules.yml
- group: design
  href: https://artifacts.apis.io/lakera/json-ld/lakera-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lakera-context.jsonld
- group: design
  href: https://artifacts.apis.io/lakera/vocabulary/lakera-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lakera-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lakera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lakera/data-model/lakera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lakera-data-model.yml
- group: build
  href: https://artifacts.apis.io/lakera/cli/lakera-cli.yml
  title: ''
  type: CLI
  url: cli/lakera-cli.yml
- group: operate
  href: https://artifacts.apis.io/lakera/changelog/lakera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lakera-changelog.yml
- group: design
  href: https://artifacts.apis.io/lakera/conventions/lakera-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lakera-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakera/conventions/lakera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lakera-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lakera.ai/
- group: design
  href: https://artifacts.apis.io/lakera/errors/lakera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lakera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lakera/conformance/lakera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lakera-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lakera/llms/lakera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lakera-llms.txt
- group: auth
  href: https://artifacts.apis.io/lakera/well-known/lakera-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lakera-help-security.txt
- group: auth
  href: https://artifacts.apis.io/lakera/well-known/lakera-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lakera-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/lakera/well-known/lakera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lakera-well-known.yml
- group: other
  href: https://artifacts.apis.io/lakera/hosts/lakera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lakera-hosts.yml
- group: build
  href: https://artifacts.apis.io/lakera/integrations/lakera-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lakera-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lakera/vendors/lakera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lakera-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.lakera.ai/en/
- group: auth
  title: ''
  type: Security
  url: https://www.lakera.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.lakera.ai/news
- group: commercial
  href: https://artifacts.apis.io/lakera/plans/lakera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lakera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lakera/rate-limits/lakera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lakera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lakera/finops/lakera-finops.yml
  title: ''
  type: FinOps
  url: finops/lakera-finops.yml
- group: agent
  href: https://artifacts.apis.io/lakera/agentic-access/lakera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lakera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lakera/security/lakera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lakera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lakera/security/lakera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lakera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lakera/security/lakera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lakera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lakera/authentication/lakera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lakera-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.lakera.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lakera.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lakera.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lakera.ai/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.lakera.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.lakera.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lakera.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://platform.lakera.ai/login
- group: start
  title: ''
  type: Signup
  url: https://platform.lakera.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lakeraai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lakeraai/
- group: other
  title: ''
  type: Events
  url: https://www.lakera.ai/events
- group: other
  title: ''
  type: Game
  url: https://gandalf.lakera.ai/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lakera.ai/llms.txt
created: '2026-05-23'
description: Lakera is an AI security company building runtime defenses for generative AI applications. Its flagship Lakera Guard API screens prompts and responses for prompt injection, jailbreaks, PII leakage, unsafe content, and policy violations, while Lakera Red provides automated red teaming and risk assessment for GenAI systems. Lakera follows an API-first architecture with a managed SaaS platform, regional endpoints, self-hosted deployments for regulated environments, and a free Gandalf training game that has driven much of the prompt injection research community.
features:
- description: Detects direct and indirect prompt injection attempts targeting LLM-powered applications and agents.
  name: Prompt Injection Detection
- description: Identifies attempts to bypass system prompts, safety policies, and model guardrails.
  name: Jailbreak Detection
- description: Screens prompts and responses for personally identifiable information leakage.
  name: PII Detection
- description: Flags unsafe, toxic, or policy-violating content in user inputs and model outputs.
  name: Content Moderation
- description: Configurable detection policies scoped to projects, models, and use cases.
  name: Custom Policies
- description: Hosted endpoints in US, EU, and APAC regions for data residency and latency.
  name: Regional Endpoints
- description: On-premises and VPC deployments for regulated industries that cannot send data to a SaaS.
  name: Self-Hosted Deployment
- description: Model Context Protocol server for embedding Lakera Guard into AI clients like Claude Code and Cursor.
  name: MCP Server
finops:
- has_sources: false
  method: generated
  name: Lakera Finops
  primary_unit: ''
  service_category: API
  slug: lakera-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lakera.png
integrations:
- description: Wrap OpenAI calls with Guard screening for input and output safety.
  name: OpenAI
- description: Screen prompts and responses from Anthropic Claude models.
  name: Anthropic
- description: Drop-in callbacks and chains for integrating Guard into LangChain applications.
  name: LangChain
- description: Screen queries and retrieved context in LlamaIndex RAG pipelines.
  name: LlamaIndex
- description: MCP server for surfacing Lakera Guard inside Claude Code, Cursor, and other MCP clients.
  name: Model Context Protocol
- description: Self-hosted Helm-based deployments with health, readiness, and liveness probes.
  name: Kubernetes
json_schemas:
- name: GetAnalyticsRequest
  property_count: 4
  slug: lakera-get-analytics-request
- name: GetAnalyticsResponse
  property_count: 4
  slug: lakera-get-analytics-response
- name: GetLogsRequest
  property_count: 8
  slug: lakera-get-logs-request
- name: GetLogsResponse
  property_count: 2
  slug: lakera-get-logs-response
- name: PolicyReadResponse
  property_count: 1
  slug: lakera-policy-read-response
- name: PolicyRequest
  property_count: 4
  slug: lakera-policy-request
- name: PolicyResponse
  property_count: 3
  slug: lakera-policy-response
- name: Project
  property_count: 4
  slug: lakera-project
- name: Projects_deleteProject_Response_200
  property_count: 0
  slug: lakera-projects-delete-project-response-200
jsonld:
- class_count: 29
  name: Lakera Context
  property_count: 69
  slug: lakera-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.lakera.ai.
  name: Lakera MCP Server
  slug: lakera-mcp-yml
modified: '2026-05-23'
name: Lakera
nav: Providers
network: true
overview: 'Lakera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Policies API, Analytics API, Logs API, and 4 more. Tagged areas include AI Security, LLM Security, Prompt Injection, Guardrails, and Red Teaming.


  The Lakera catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lakera''s developer surface includes CLI, changelog, support, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: Lakera Plans Pricing
  plan_count: 2
  slug: lakera-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Lakera Rate Limits
  slug: lakera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Lakera API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: lakera-rules
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 17.9
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.32
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 57.6
    discoverability: 78.3
    operational_transparency: 19.0
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lakera/lakera-2026-06-20T184245.png
security:
- kind: authentication
  name: Lakera Authentication
  slug: lakera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lakera Domain Security
  slug: lakera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lakera Vulnerability Disclosure
  slug: lakera-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Lakera Trust Center
  slug: lakera-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 1
skills:
- name: lakera-create-and-retrieve-project
  slug: lakera-create-and-retrieve-project
  url: https://artifacts.apis.io/lakera/skills/lakera-create-and-retrieve-project.md
slug: lakera
tags:
- AI Security
- LLM Security
- Prompt Injection
- Guardrails
- Red Teaming
- Generative AI
use_cases:
- description: Screen inputs and outputs of chatbots, copilots, and RAG applications for prompt injection and unsafe content.
  name: LLM Application Guardrails
- description: Inspect tool inputs, retrieved context, and agent reasoning steps for indirect prompt injection.
  name: AI Agent Protection
- description: Govern employee use of public LLMs and prevent sensitive data exfiltration.
  name: Workforce AI Security
- description: Run automated adversarial assessments against pre-production GenAI applications.
  name: GenAI Red Teaming
- description: Self-host Guard in financial services, healthcare, and government environments with strict data residency.
  name: Regulated Industry Deployments
website: https://www.lakera.ai/
---
