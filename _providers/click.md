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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 3
  name: Click Agentic Access
  operation_count: 49
  slug: click-agentic-access
  summary_line: 49 operations · 23 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Configure reusable agents. Every configuration change creates an immutable version, and each session starts from a specific version, so you can roll out changes deliberately.
  name: Click Agents API
  slug: click-agents-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: 'Store model, sandbox, web search and browser provider API keys in `/credentials`. `category` identifies the use: `model`, `sandbox`, `web_search` or `browser`. Click validates provider-specific settin'
  name: Click BYO credentials API
  slug: click-byo-credentials-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Upload files for the agent to work on, and download the files it publishes. Uploaded files, published outputs and reserved pending publications share the tenant's file storage capacity shown in the [d
  name: Click Files API
  slug: click-files-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Discover model providers, model IDs and capabilities before selecting a model.
  name: Click Model catalog API
  slug: click-model-catalog-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Create, list and revoke the keys that authenticate requests to this API. Each key has full access to its tenant, including key management.
  name: Click Platform API keys API
  slug: click-platform-api-keys-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: A session is one durable conversation started from an agent version. Submit input, stream progress, and read history, submissions and tool calls. Sessions start in `standby`, become `active` when proc
  name: Click Sessions API
  slug: click-sessions-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Upload, inspect and attach tenant-owned, immutable skill versions. Skills provide instructions and supporting files without requiring a sandbox.
  name: Click Skills API
  slug: click-skills-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Store your MCP servers (Streamable HTTP) and HTTP tool endpoints in `/connections` with `type` `mcp` or `http`, then grant agents the tools they need. Click validates the configuration at creation and
  name: Click Tool connections API
  slug: click-tool-connections-api
- baseURL: https://api.useclick.ai
  baseurl_source: declared
  description: Receive background results through signed HTTPS requests when a submission finishes or an artifact is published. Subscribe a public HTTPS URL to `submission.updated`, `artifact.created`, or both. - **
  name: Click Webhooks API
  slug: click-webhooks-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/click/agentic-access/click-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/click-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/click/rules/click-rules.yml
  title: ''
  type: Spectral
  url: rules/click-rules.yml
- group: design
  href: https://artifacts.apis.io/click/json-ld/click-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/click-context.jsonld
- group: design
  href: https://artifacts.apis.io/click/vocabulary/click-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/click-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/click/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/click/data-model/click-data-model.yml
  title: ''
  type: DataModel
  url: data-model/click-data-model.yml
- group: design
  href: https://artifacts.apis.io/click/conventions/click-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/click-conventions.yml
- group: design
  href: https://artifacts.apis.io/click/conventions/click-conventions.yml
  title: ''
  type: Conventions
  url: conventions/click-conventions.yml
- group: auth
  href: https://artifacts.apis.io/click/authentication/click-authentication.yml
  title: ''
  type: Authentication
  url: authentication/click-authentication.yml
- group: design
  href: https://artifacts.apis.io/click/errors/click-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/click-problem-types.yml
- group: design
  href: https://artifacts.apis.io/click/conformance/click-conformance.yml
  title: ''
  type: Conformance
  url: conformance/click-conformance.yml
- group: agent
  href: https://artifacts.apis.io/click/llms/click-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/click-llms.txt
- group: other
  href: https://artifacts.apis.io/click/hosts/click-hosts.yml
  title: ''
  type: Hosts
  url: hosts/click-hosts.yml
- group: other
  href: https://artifacts.apis.io/click/vendors/click-vendors.yml
  title: ''
  type: Vendors
  url: vendors/click-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useclick.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useclick.ai/privacy
- group: auth
  href: https://artifacts.apis.io/click/security/click-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/click-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useclick.ai
- group: docs
  title: ''
  type: APIReference
  url: https://useclick.ai/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://useclick.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://useclick.ai/signup
- group: start
  title: ''
  type: Login
  url: https://useclick.ai/login
created: '2026-12-14'
description: Click provides a managed agents API that enables developers to run serverless AI agents with any model, integrate tools, and receive streamed results or webhooks upon completion. The platform offers durable sessions, tool execution, and sandboxed environments, targeting developers building conversational AI, automation, and workflow orchestration solutions. Backed by Y Combinator and NVIDIA Inception, Click aims to simplify AI agent deployment through a robust, scalable API.
image: https://useclick.ai/brand/click-mark-profile-512.png
json_schemas:
- name: AgentConfig
  property_count: 6
  slug: click-agent-config
- name: CreateSubmission
  property_count: 0
  slug: click-create-submission
- name: SkillVersionContents
  property_count: 8
  slug: click-skill-version-contents
- name: State
  property_count: 7
  slug: click-state
- name: Submission
  property_count: 9
  slug: click-submission
- name: ToolCall
  property_count: 15
  slug: click-tool-call
jsonld:
- class_count: 73
  name: Click Context
  property_count: 106
  slug: click-context
layout: provider
modified: '2026-12-14'
name: Click
nav: Providers
network: true
overview: 'Click publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, BYO credentials API, Files API, and 6 more. Tagged areas include Managed Agents and Serverless.


  The Click catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Click''s developer surface includes authentication, API reference, pricing, signup flow, and 18 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Click API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 6
  slug: click-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 24.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Click Authentication
  slug: click-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Click Domain Security
  slug: click-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: basic
  slug: click-basic
  url: https://artifacts.apis.io/click/skills/click-basic.md
slug: click
tags:
- Managed Agents
- Serverless
website: https://useclick.ai
---
