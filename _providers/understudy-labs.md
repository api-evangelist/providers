---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Understudy Labs Agentic Access
  operation_count: 20
  slug: understudy-labs-agentic-access
  summary_line: 20 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Anthropic- and OpenAI-compatible LLM proxy at api.understudylabs.com. POST /v1/messages (Anthropic Messages), POST /v1/chat/completions (OpenAI Chat Completions), POST /v1/messages/count_tokens, GET /
  name: Understudy Gateway API
  slug: understudy-gateway-api
- description: REST surface behind the dashboard and CLI, served from the gateway host under /admin/v1 and /customer/v1, org-scoped and authenticated with sk_* bearer keys. Covers API key mint/list/revoke, project C
  name: Understudy Control Plane API
  slug: understudy-control-plane-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Capabilities API from Understudy Labs — 1 operation(s) for capabilities.
  name: Understudy Labs Capabilities API
  slug: understudy-labs-capabilities-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Conversations API from Understudy Labs — 1 operation(s) for conversations.
  name: Understudy Labs Conversations API
  slug: understudy-labs-conversations-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Downloads API from Understudy Labs — 3 operation(s) for downloads.
  name: Understudy Labs Downloads API
  slug: understudy-labs-downloads-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Feedback API from Understudy Labs — 1 operation(s) for feedback.
  name: Understudy Labs Feedback API
  slug: understudy-labs-feedback-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Metrics API from Understudy Labs — 1 operation(s) for metrics.
  name: Understudy Labs Metrics API
  slug: understudy-labs-metrics-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Models API from Understudy Labs — 2 operation(s) for models.
  name: Understudy Labs Models API
  slug: understudy-labs-models-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Residency API from Understudy Labs — 6 operation(s) for residency.
  name: Understudy Labs Residency API
  slug: understudy-labs-residency-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Runs API from Understudy Labs — 2 operation(s) for runs.
  name: Understudy Labs Runs API
  slug: understudy-labs-runs-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Status API from Understudy Labs — 1 operation(s) for status.
  name: Understudy Labs Status API
  slug: understudy-labs-status-api
- baseURL: https://api.understudylabs.com
  baseurl_source: declared
  description: The Supervision API from Understudy Labs — 1 operation(s) for supervision.
  name: Understudy Labs Supervision API
  slug: understudy-labs-supervision-api
arazzos:
- description: 'The core Understudy Desktop journey over the loopback Agent API - pick a model from the catalog, start and track its download, add a residency slot, assign and warm the model in the slot, then send a '
  name: Download, warm, and chat with a local model on Understudy Desktop
  slug: understudy-labs-download-warm-and-chat
artifact_total: 31
collections:
- collection_type: open
  name: Understudy Desktop Agent Capabilities API
  slug: open-understudy-labs-capabilities-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Conversations API
  slug: open-understudy-labs-conversations-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Downloads API
  slug: open-understudy-labs-downloads-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Feedback API
  slug: open-understudy-labs-feedback-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Metrics API
  slug: open-understudy-labs-metrics-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Models API
  slug: open-understudy-labs-models-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Residency API
  slug: open-understudy-labs-residency-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Runs API
  slug: open-understudy-labs-runs-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Status API
  slug: open-understudy-labs-status-api
- collection_type: open
  name: Understudy Desktop Agent Capabilities Supervision API
  slug: open-understudy-labs-supervision-api
common:
- group: other
  href: https://artifacts.apis.io/understudy-labs/capabilities/understudy-labs-capability-edges.yml
  title: Understudy Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/understudy-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/understudy-labs/overlays/understudy-labs-desktop-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/understudy-labs-desktop-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/understudy-labs/agentic-access/understudy-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/understudy-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/understudy-labs/authentication/understudy-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/understudy-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/understudy-labs/security/understudy-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/understudy-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://understudylabs.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.understudylabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.understudylabs.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.understudylabs.com/reference/proxy-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.understudylabs.com/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.understudylabs.com
- group: operate
  title: ''
  type: Support
  url: https://understudylabs.com/contact
- group: company
  title: ''
  type: Blog
  url: https://understudylabs.com/research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/understudylabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://understudylabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://understudylabs.com/privacy
- group: agent
  href: https://artifacts.apis.io/understudy-labs/llms/understudy-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/understudy-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/understudy-labs/well-known/understudy-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/understudy-labs-well-known.yml
- group: agent
  href: https://artifacts.apis.io/understudy-labs/mcp/understudy-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/understudy-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/understudy-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/understudy-labs/errors/understudy-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/understudy-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/understudy-labs/conventions/understudy-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/understudy-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/understudy-labs/lifecycle/understudy-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/understudy-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/understudy-labs/conformance/understudy-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/understudy-labs-conformance.yml
- group: build
  href: https://artifacts.apis.io/understudy-labs/packages/understudy-labs-packages.yml
  title: ''
  type: Packages
  url: packages/understudy-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/understudy-labs/cli/understudy-labs-cli.yml
  title: ''
  type: CLI
  url: cli/understudy-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/understudy-labs/changelog/understudy-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/understudy-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/understudy-labs/data-model/understudy-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/understudy-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/understudy-labs/arazzo/understudy-labs-download-warm-and-chat.yml
  title: Download, warm, and chat with a local model on Understudy Desktop
  type: Arazzo
  url: arazzo/understudy-labs-download-warm-and-chat.yml
- group: commercial
  href: https://artifacts.apis.io/understudy-labs/terms/understudy-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/understudy-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/understudy-labs/privacy/understudy-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/understudy-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/understudy-labs/eligibility/understudy-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/understudy-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/understudy-labs/ai-preferences/understudy-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/understudy-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/understudy-labs/data-license/understudy-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/understudy-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/understudylabs/orchestra-agent-tools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/understudylabs/lowermyaibill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/understudylabs/usagectl
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/understudylabs/understudy-cli
created: '2026-07-17'
description: Understudy Labs (YC S26) is an LLM gateway and model-optimization platform that helps teams move repeated production LLM workloads onto open-weight models they own. The Understudy gateway is a drop-in replacement for the Anthropic and OpenAI API endpoints that captures request/response traces by project and workload, routes measured slices of traffic to managed open models, and falls back safely. A REST control plane manages keys, projects, workloads, routing, captures, evaluation cohorts, and reporting, while the MIT-licensed understudy-agent-tools repo ships a CLI, a coding-agent skill library, a local MCP server, and Understudy Desktop with a documented loopback OpenAPI 3.1 contract.
image: https://bookface-images.s3.amazonaws.com/small_logos/034b1bab6d92bd99439aee47bf2312630046798c.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 6 tools listed.
  name: Understudy Labs MCP Server
  slug: understudy-explore
modified: '2026-07-21'
name: Understudy Labs
nav: Providers
network: true
overview: 'Understudy Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Capabilities API, Conversations API, Downloads API, and 9 more. Tagged areas include Artificial Intelligence, LLM Gateway, Machine Learning, Open Source, and Model Routing.


  The Understudy Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Understudy Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, CLI, and 31 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Understudy Labs API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: understudy-labs-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 48.8
    developer_ergonomics: 72.1
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/understudy-labs/understudy-labs-2026-08-17T082556.png
security:
- kind: authentication
  name: Understudy Labs Authentication
  slug: understudy-labs-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Understudy Labs Domain Security
  slug: understudy-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: check-routing-health
  slug: understudy-labs-check-routing-health
  url: https://artifacts.apis.io/understudy-labs/skills/understudy-labs-check-routing-health.md
- name: understudy
  slug: understudy-labs-understudy-orchestrator
  url: https://artifacts.apis.io/understudy-labs/skills/understudy-labs-understudy-orchestrator.md
- name: use-understudy-gateway
  slug: understudy-labs-use-understudy-gateway
  url: https://artifacts.apis.io/understudy-labs/skills/understudy-labs-use-understudy-gateway.md
slug: understudy-labs
tags:
- Artificial Intelligence
- LLM Gateway
- Machine Learning
- Open Source
- Model Routing
- Evaluation
- Fine-Tuning
- AI Infrastructure
- Developer Tools
website: https://understudylabs.com
---
