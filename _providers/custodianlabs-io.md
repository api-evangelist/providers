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
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 1
  name: Custodian Labs Agentic Access
  operation_count: 77
  slug: custodianlabs-io-agentic-access
  summary_line: 77 operations · 60 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: Remote MCP server over streamable HTTP that lets an AI assistant browse Custodian templates, models, tools and routing modes, validate an agent spec and generate runnable custodian_labs Python code. A
  name: Custodian Labs AI Agent Builder MCP Server
  slug: custodianlabs-io-mcp-server
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The assistants API from Custodian Labs, for assistants.
  name: Custodian Labs Assistants API
  slug: custodianlabs-io-assistants-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The chat API from Custodian Labs, for chat.
  name: Custodian Labs Chat API
  slug: custodianlabs-io-chat-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The collections API from Custodian Labs, for collections.
  name: Custodian Labs Collections API
  slug: custodianlabs-io-collections-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The credentials API from Custodian Labs, for credentials.
  name: Custodian Labs Credentials API
  slug: custodianlabs-io-credentials-api
- baseURL: https://privacy.custodianlabs.io
  baseurl_source: declared
  description: The Custodian AI De Identification API API from Custodian Labs, for custodian ai de identification api.
  name: Custodian Labs Custodian AI De Identification API
  slug: custodianlabs-io-custodian-ai-de-identification-api-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The custodian-squads API from Custodian Labs, for custodian-squads.
  name: Custodian Labs Custodian Squads API
  slug: custodianlabs-io-custodian-squads-api
- baseURL: https://privacy.custodianlabs.io
  baseurl_source: declared
  description: The de-identification API from Custodian Labs, for de-identification.
  name: Custodian Labs De Identification API
  slug: custodianlabs-io-de-identification-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The deployments API from Custodian Labs, for deployments.
  name: Custodian Labs Deployments API
  slug: custodianlabs-io-deployments-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The flow-builder API from Custodian Labs, for flow-builder.
  name: Custodian Labs Flow Builder API
  slug: custodianlabs-io-flow-builder-api
- baseURL: https://privacy.custodianlabs.io
  baseurl_source: declared
  description: The guards API from Custodian Labs, for guards.
  name: Custodian Labs Guards API
  slug: custodianlabs-io-guards-api
- baseURL: https://privacy.custodianlabs.io
  baseurl_source: declared
  description: The masking API from Custodian Labs, for masking.
  name: Custodian Labs Masking API
  slug: custodianlabs-io-masking-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The privacy API from Custodian Labs, for privacy.
  name: Custodian Labs Privacy API
  slug: custodianlabs-io-privacy-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The rag API from Custodian Labs, for rag.
  name: Custodian Labs Rag API
  slug: custodianlabs-io-rag-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The security-admin API from Custodian Labs, for security-admin.
  name: Custodian Labs Security Admin API
  slug: custodianlabs-io-security-admin-api
- baseURL: https://platform.custodianlabs.io
  baseurl_source: declared
  description: The system API from Custodian Labs, for system.
  name: Custodian Labs System API
  slug: custodianlabs-io-system-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/custodianlabs-io/agentic-access/custodianlabs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/custodianlabs-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/custodianlabs-io/rate-limits/custodianlabs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/custodianlabs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/custodianlabs-io/plans/custodianlabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/custodianlabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/rules/custodianlabs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/custodianlabs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/json-ld/custodianlabs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/custodianlabs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/vocabulary/custodianlabs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/custodianlabs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/custodianlabs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/data-model/custodianlabs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/custodianlabs-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/conventions/custodianlabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/custodianlabs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/lifecycle/custodianlabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/custodianlabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/errors/custodianlabs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/custodianlabs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/custodianlabs-io/conformance/custodianlabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/custodianlabs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/custodianlabs-io/llms/custodianlabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/custodianlabs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/custodianlabs-io/mcp/custodianlabs-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/custodianlabs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/custodianlabs-io/mcp/custodianlabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/custodianlabs-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/custodianlabs-io/hosts/custodianlabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/custodianlabs-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/custodianlabs-io/integrations/custodianlabs-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/custodianlabs-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/custodianlabs-io/packages/custodianlabs-io-packages.yml
  title: ''
  type: SDKs
  url: packages/custodianlabs-io-packages.yml
- group: build
  href: https://artifacts.apis.io/custodianlabs-io/packages/custodianlabs-io-packages.yml
  title: ''
  type: Packages
  url: packages/custodianlabs-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/custodianlabs-io/authentication/custodianlabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/custodianlabs-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/custodianlabs-io/security/custodianlabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/custodianlabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://custodianlabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.custodianlabs.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.custodianlabs.io/api/platform/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.custodianlabs.io/agents/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.custodianlabs.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Custodian-Labs
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.custodianlabs.io/account/plans-and-limits
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.custodianlabs.io/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://dashboard.custodianlabs.io/auth/login
- group: start
  title: ''
  type: Portal
  url: https://dashboard.custodianlabs.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.custodianlabs.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.custodianlabs.io/legal/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.custodianlabs.io/legal/cookie-policy
- group: company
  title: ''
  type: Partners
  url: https://www.custodianlabs.io/partners
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/keGjW4JnZT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/custodian-labs/about/
- group: other
  title: ''
  type: X
  url: https://x.com/custodianlabs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.custodianlabs.io/legal/data-request
created: '2026-12-24'
description: Custodian Labs (Custodian Labs Limited, New Zealand) runs an AI agent platform for building, deploying and hosting AI agents and multi-agent squads, with session memory, retrieval (RAG), built-in tools and routing across many hosted models. Its proprietary Guardian Layer detects and de-identifies personal and sensitive data (PII) in text and files before it reaches any model. Developers use a REST Platform API, a Guardian Layer de-identification API, Python and TypeScript SDKs, and a remote MCP server (listed in the official MCP Registry as Custodian Labs AI Agent Builder) that designs agents and generates SDK code.
image: https://www.custodianlabs.io/brand/icons/custodian-app-icon-512.png
json_schemas:
- name: AgentSummaryResponse
  property_count: 13
  slug: custodianlabs-io-agent-summary-response
- name: AgentTeamCreateRequest
  property_count: 10
  slug: custodianlabs-io-agent-team-create-request
- name: AgentTeamUpdateRequest
  property_count: 10
  slug: custodianlabs-io-agent-team-update-request
- name: AssistantResponse
  property_count: 13
  slug: custodianlabs-io-assistant-response
- name: AssistantUpdateRequest
  property_count: 11
  slug: custodianlabs-io-assistant-update-request
- name: Body_deidentify_csv_proprietary_api_v1_deidentify_text_proprietary_outputs_csv_post
  property_count: 7
  slug: custodianlabs-io-body-deidentify-csv-proprietary-api-v1-deidentify-text-proprietary-outputs-csv-post
- name: Body_deidentify_docx_proprietary_api_v1_deidentify_text_proprietary_outputs_docx_post
  property_count: 7
  slug: custodianlabs-io-body-deidentify-docx-proprietary-api-v1-deidentify-text-proprietary-outputs-docx-post
- name: Body_deidentify_pdf_proprietary_api_v1_deidentify_text_proprietary_outputs_pdf_post
  property_count: 7
  slug: custodianlabs-io-body-deidentify-pdf-proprietary-api-v1-deidentify-text-proprietary-outputs-pdf-post
- name: Body_deidentify_txt_proprietary_api_v1_deidentify_text_proprietary_outputs_txt_post
  property_count: 7
  slug: custodianlabs-io-body-deidentify-txt-proprietary-api-v1-deidentify-text-proprietary-outputs-txt-post
- name: MaskRequest
  property_count: 6
  slug: custodianlabs-io-mask-request
- name: ProprietaryTop2DeIDRequest
  property_count: 9
  slug: custodianlabs-io-proprietary-top2-de-idrequest
- name: TeamChatResponse
  property_count: 14
  slug: custodianlabs-io-team-chat-response
jsonld:
- class_count: 80
  name: Custodianlabs Io Context
  property_count: 156
  slug: custodianlabs-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.custodianlabs.io over streamable HTTP requiring an API key; 9 tools listed.
  name: Custodian Labs MCP Server
  slug: io-custodianlabs-ai-agent-builder
modified: '2026-12-24'
name: Custodian Labs
nav: Providers
network: true
overview: 'Custodian Labs publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Assistants API, Chat API, Collections API, and 13 more. Tagged areas include Company, AI Agents, Artificial Intelligence, Multi-Agent, and Privacy.


  The Custodian Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Custodian Labs'' developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Custodian Labs Plans Pricing
  plan_count: 3
  slug: custodianlabs-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: Custodian Labs Rate Limits
  slug: custodianlabs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Custodian Labs API Rules
  rule_count: 49
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 8
  slug: custodianlabs-io-rules
score:
  band: strong
  composite: 56.5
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
    base: 56.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Custodian Labs Authentication
  slug: custodianlabs-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Custodian Labs Domain Security
  slug: custodianlabs-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: build-a-rag-agent
  slug: custodianlabs-io-build-a-rag-agent
  url: https://artifacts.apis.io/custodianlabs-io/skills/custodianlabs-io-build-a-rag-agent.md
- name: deidentify-sensitive-data
  slug: custodianlabs-io-deidentify-sensitive-data
  url: https://artifacts.apis.io/custodianlabs-io/skills/custodianlabs-io-deidentify-sensitive-data.md
- name: deploy-a-squad
  slug: custodianlabs-io-deploy-a-squad
  url: https://artifacts.apis.io/custodianlabs-io/skills/custodianlabs-io-deploy-a-squad.md
- name: deploy-an-agent
  slug: custodianlabs-io-deploy-an-agent
  url: https://artifacts.apis.io/custodianlabs-io/skills/custodianlabs-io-deploy-an-agent.md
- name: organize-deployments-into-collections
  slug: custodianlabs-io-organize-deployments-into-collections
  url: https://artifacts.apis.io/custodianlabs-io/skills/custodianlabs-io-organize-deployments-into-collections.md
slug: custodianlabs-io
tags:
- Company
- AI Agents
- Artificial Intelligence
- Multi-Agent
- Privacy
- PII
- De-Identification
- RAG
- MCP
- LLM
website: https://custodianlabs.io/
---
