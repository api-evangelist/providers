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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Magnitude Agentic Access
  operation_count: 44
  slug: magnitude-agentic-access
  summary_line: 44 operations · 24 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The anthropic API from Magnitude, for anthropic.
  name: Magnitude Anthropic API
  slug: magnitude-anthropic-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The candidates API from Magnitude, for candidates.
  name: Magnitude Candidates API
  slug: magnitude-candidates-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The chat API from Magnitude, for chat.
  name: Magnitude Chat API
  slug: magnitude-chat-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The downloads API from Magnitude, for downloads.
  name: Magnitude Downloads API
  slug: magnitude-downloads-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The explore API from Magnitude, for explore.
  name: Magnitude Explore API
  slug: magnitude-explore-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The hugging-face API from Magnitude, for hugging-face.
  name: Magnitude Hugging Face API
  slug: magnitude-hugging-face-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The inference API from Magnitude, for inference.
  name: Magnitude Inference API
  slug: magnitude-inference-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The local-models API from Magnitude, for local-models.
  name: Magnitude Local Models API
  slug: magnitude-local-models-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The models API from Magnitude, for models.
  name: Magnitude Models API
  slug: magnitude-models-api
- baseURL: http://127.0.0.1:10100/inference
  baseurl_source: declared
  description: The system API from Magnitude, for system.
  name: Magnitude System API
  slug: magnitude-system-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/magnitude/agentic-access/magnitude-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magnitude-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/magnitude/rules/magnitude-rules.yml
  title: ''
  type: Spectral
  url: rules/magnitude-rules.yml
- group: design
  href: https://artifacts.apis.io/magnitude/json-ld/magnitude-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magnitude-context.jsonld
- group: design
  href: https://artifacts.apis.io/magnitude/vocabulary/magnitude-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magnitude-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/magnitude/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/magnitude/data-model/magnitude-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magnitude-data-model.yml
- group: build
  href: https://artifacts.apis.io/magnitude/cli/magnitude-cli.yml
  title: ''
  type: CLI
  url: cli/magnitude-cli.yml
- group: operate
  href: https://artifacts.apis.io/magnitude/changelog/magnitude-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/magnitude-changelog.yml
- group: design
  href: https://artifacts.apis.io/magnitude/conventions/magnitude-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magnitude-conventions.yml
- group: auth
  href: https://artifacts.apis.io/magnitude/authentication/magnitude-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magnitude-authentication.yml
- group: operate
  href: https://artifacts.apis.io/magnitude/lifecycle/magnitude-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/magnitude-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/magnitude/lifecycle/magnitude-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/magnitude-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/magnitude/errors/magnitude-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/magnitude-problem-types.yml
- group: design
  href: https://artifacts.apis.io/magnitude/conformance/magnitude-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magnitude-conformance.yml
- group: other
  href: https://artifacts.apis.io/magnitude/overlays/magnitude-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/magnitude-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/magnitude/llms/magnitude-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magnitude-llms.txt
- group: agent
  href: https://artifacts.apis.io/magnitude/llms/magnitude-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magnitude-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/magnitude/a2a/magnitude-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/magnitude-a2a.yml
- group: build
  href: https://artifacts.apis.io/magnitude/mcp/magnitude-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/magnitude-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/magnitude/mcp/magnitude-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/magnitude-mcp.yml
- group: agent
  href: https://artifacts.apis.io/magnitude/well-known/magnitude-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magnitude-well-known.yml
- group: other
  href: https://artifacts.apis.io/magnitude/hosts/magnitude-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/magnitude-hosts.yml
- group: build
  href: https://artifacts.apis.io/magnitude/integrations/magnitude-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/magnitude-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/magnitude/vendors/magnitude-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/magnitude-vendors.yml
- group: build
  href: https://artifacts.apis.io/magnitude/packages/magnitude-packages.yml
  title: ''
  type: SDKs
  url: packages/magnitude-packages.yml
- group: build
  href: https://artifacts.apis.io/magnitude/packages/magnitude-packages.yml
  title: ''
  type: Packages
  url: packages/magnitude-packages.yml
- group: company
  title: ''
  type: Website
  url: https://magnitude.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.magnitude.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.magnitude.dev/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.magnitude.dev/api/overview
- group: docs
  title: ''
  type: CLIReference
  url: https://docs.magnitude.dev/reference
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magnitudedev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/magnitudedev/magnitude
- group: other
  title: ''
  type: Download
  url: https://magnitude.dev/download
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/EHt48pPWdC
- group: other
  title: ''
  type: X
  url: https://x.com/usemagnitude
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usemagnitude
- group: auth
  href: https://artifacts.apis.io/magnitude/security/magnitude-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnitude-domain-security.yml
created: '2026-12-23'
description: Magnitude (Y Combinator-backed, founded 2025) builds an open source local inference engine and server that spreads open models across a machine's GPU, RAM and SSD so they run on everyday Macs and PCs. It ships a desktop app, a CLI and a Docker image, downloads models from Hugging Face, and exposes a local OpenAI-compatible and Anthropic-compatible inference API so coding agents such as Claude Code, Codex, OpenCode and Cline can use locally hosted models.
image: https://magnitude.dev/og-image.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 31
  slug: magnitude-chat-completion-request
- name: HardwareSnapshot
  property_count: 23
  slug: magnitude-hardware-snapshot
- name: HuggingFaceRepositoryCheck
  property_count: 0
  slug: magnitude-hugging-face-repository-check
- name: ModelAssessment
  property_count: 0
  slug: magnitude-model-assessment
- name: ResponseCreateRequest
  property_count: 21
  slug: magnitude-response-create-request
- name: ResponseObject
  property_count: 22
  slug: magnitude-response-object
jsonld:
- class_count: 120
  name: Magnitude Context
  property_count: 256
  slug: magnitude-context
layout: provider
mcp_servers:
- description: Magnitude's only published MCP server is `magnitude-mcp`, a local stdio server from its earlier open source vision-first browser-agent product (github.com/magnitudedev/browser-agent). It lets an MCP c
  name: Magnitude MCP
  slug: magnitude-mcp
modified: '2026-12-23'
name: Magnitude
nav: Providers
network: true
overview: 'Magnitude publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Anthropic API, Candidates API, Chat API, and 7 more. Tagged areas include Company, Artificial Intelligence, Local Inference, Open Source, and LLM.


  The Magnitude catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Magnitude''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, support, and 31 more developer resources.'
plans:
- name: Magnitude Plans Pricing
  plan_count: 0
  slug: magnitude-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Magnitude Rate Limits
  slug: magnitude-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Magnitude API Rules
  rule_count: 39
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 5
  slug: magnitude-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.13
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 64.3
    developer_ergonomics: 62.2
    discoverability: 71.7
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Magnitude Authentication
  slug: magnitude-authentication
  summary_line: none/http-bearer/apiKey · 3 schemes
- kind: domain-security
  name: Magnitude Domain Security
  slug: magnitude-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: magnitude-acquire-and-load-model
  slug: magnitude-acquire-and-load-model
  url: https://artifacts.apis.io/magnitude/skills/magnitude-acquire-and-load-model.md
- name: magnitude-anthropic-messages
  slug: magnitude-anthropic-messages
  url: https://artifacts.apis.io/magnitude/skills/magnitude-anthropic-messages.md
- name: magnitude-local-chat-completion
  slug: magnitude-local-chat-completion
  url: https://artifacts.apis.io/magnitude/skills/magnitude-local-chat-completion.md
slug: magnitude
tags:
- Company
- Artificial Intelligence
- Local Inference
- Open Source
- LLM
- Developer Tools
- CLI
- OpenAI-Compatible
website: https://magnitude.dev
---
