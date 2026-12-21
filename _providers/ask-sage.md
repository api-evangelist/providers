---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 208
  human_in_the_loop: 16
  name: Ask Sage Agentic Access
  operation_count: 316
  slug: ask-sage-agentic-access
  summary_line: 316 operations · 208 acting · 16 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Admin operations for organization management
  name: Ask Sage Admin API
  slug: ask-sage-admin-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Agent builder workflow and agent management
  name: Ask Sage Agent Builder API
  slug: ask-sage-agent-builder-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Token allocation and distribution policies
  name: Ask Sage Allocation API
  slug: ask-sage-allocation-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: API key operations
  name: Ask Sage API Key Management API
  slug: ask-sage-api-key-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Audio processing (TTS/STT)
  name: Ask Sage Audio API
  slug: ask-sage-audio-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: User authentication and authorization
  name: Ask Sage Authentication API
  slug: ask-sage-authentication-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Chat session operations
  name: Ask Sage Chat Management API
  slug: ask-sage-chat-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Text generation and completions
  name: Ask Sage Completions API
  slug: ask-sage-completions-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: System configuration endpoints
  name: Ask Sage Configuration API
  slug: ask-sage-configuration-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Dataset operations and permissions
  name: Ask Sage Dataset Management API
  slug: ask-sage-dataset-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Knowledge dataset management
  name: Ask Sage Datasets API
  slug: ask-sage-datasets-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Deep agent operations
  name: Ask Sage Deep Agent API
  slug: ask-sage-deep-agent-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: The Execute Agent API from Ask Sage — 1 operation(s) for execute agent.
  name: Ask Sage Execute Agent API
  slug: ask-sage-execute-agent-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: User feedback operations
  name: Ask Sage Feedback API
  slug: ask-sage-feedback-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: File processing and analysis
  name: Ask Sage Files API
  slug: ask-sage-files-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: The List Agents API from Ask Sage — 1 operation(s) for list agents.
  name: Ask Sage List Agents API
  slug: ask-sage-list-agents-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Model Context Protocol server management
  name: Ask Sage MCP Servers API
  slug: ask-sage-mcp-servers-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Memo management within workbooks
  name: Ask Sage Memos API
  slug: ask-sage-memos-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: AI model management
  name: Ask Sage Models API
  slug: ask-sage-models-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Plugin execution and management
  name: Ask Sage Plugins API
  slug: ask-sage-plugins-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Source management within workbooks
  name: Ask Sage Sources API
  slug: ask-sage-sources-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Superadmin system operations
  name: Ask Sage Superadmin API
  slug: ask-sage-superadmin-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: System utilities and health checks
  name: Ask Sage System API
  slug: ask-sage-system-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Tabular data ingestion and querying
  name: Ask Sage Tabular Data API
  slug: ask-sage-tabular-data-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Token request and approval workflow
  name: Ask Sage Token Requests API
  slug: ask-sage-token-requests-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 3
  description: Model training and content ingestion
  name: Ask Sage Training API
  slug: ask-sage-training-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Token usage tracking
  name: Ask Sage Usage API
  slug: ask-sage-usage-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: User data and logs
  name: Ask Sage User Information API
  slug: ask-sage-user-information-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: User profile and settings management
  name: Ask Sage User Management API
  slug: ask-sage-user-management-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 1
  description: Utility endpoints
  name: Ask Sage Utilities API
  slug: ask-sage-utilities-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  conformant_ops: 0
  description: Widget/bot management
  name: Ask Sage Widgets API
  slug: ask-sage-widgets-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Workbook management
  name: Ask Sage Workbooks API
  slug: ask-sage-workbooks-api
- baseURL: https://api.asksage.ai/server
  baseurl_source: declared
  description: Organization management
  name: Ask Sage Organization API
  slug: ask-sage-organization-api
artifact_total: 74
collections:
- collection_type: open
  name: Ask Sage Server Admin API
  slug: open-ask-sage-admin-api
- collection_type: open
  name: Ask Sage Server Admin Agent Builder API
  slug: open-ask-sage-agent-builder-api
- collection_type: open
  name: Ask Sage Server Admin Allocation API
  slug: open-ask-sage-allocation-api
- collection_type: open
  name: Ask Sage Server Admin API Key Management API
  slug: open-ask-sage-api-key-management-api
- collection_type: open
  name: Ask Sage Server Admin Audio API
  slug: open-ask-sage-audio-api
- collection_type: open
  name: Ask Sage Server Admin Authentication API
  slug: open-ask-sage-authentication-api
- collection_type: open
  name: Ask Sage Server Admin Chat Management API
  slug: open-ask-sage-chat-management-api
- collection_type: open
  name: Ask Sage Server Admin Completions API
  slug: open-ask-sage-completions-api
- collection_type: open
  name: Ask Sage Server Admin Configuration API
  slug: open-ask-sage-configuration-api
- collection_type: open
  name: Ask Sage Server Admin Dataset Management API
  slug: open-ask-sage-dataset-management-api
- collection_type: open
  name: Ask Sage Server Admin Datasets API
  slug: open-ask-sage-datasets-api
- collection_type: open
  name: Ask Sage Server Admin Deep Agent API
  slug: open-ask-sage-deep-agent-api
- collection_type: open
  name: Ask Sage Server Admin Execute Agent API
  slug: open-ask-sage-execute-agent-api
- collection_type: open
  name: Ask Sage Server Admin Feedback API
  slug: open-ask-sage-feedback-api
- collection_type: open
  name: Ask Sage Server Admin Files API
  slug: open-ask-sage-files-api
- collection_type: open
  name: Ask Sage Server Admin List Agents API
  slug: open-ask-sage-list-agents-api
- collection_type: open
  name: Ask Sage Server Admin MCP Servers API
  slug: open-ask-sage-mcp-servers-api
- collection_type: open
  name: Ask Sage Server Admin Memos API
  slug: open-ask-sage-memos-api
- collection_type: open
  name: Ask Sage Server Admin Models API
  slug: open-ask-sage-models-api
- collection_type: open
  name: Ask Sage Server Admin Plugins API
  slug: open-ask-sage-plugins-api
- collection_type: open
  name: Ask Sage Server Admin Sources API
  slug: open-ask-sage-sources-api
- collection_type: open
  name: Ask Sage Server Admin Superadmin API
  slug: open-ask-sage-superadmin-api
- collection_type: open
  name: Ask Sage Server Admin System API
  slug: open-ask-sage-system-api
- collection_type: open
  name: Ask Sage Server Admin Tabular Data API
  slug: open-ask-sage-tabular-data-api
- collection_type: open
  name: Ask Sage Server Admin Token Requests API
  slug: open-ask-sage-token-requests-api
- collection_type: open
  name: Ask Sage Server Admin Training API
  slug: open-ask-sage-training-api
- collection_type: open
  name: Ask Sage Server Admin Usage API
  slug: open-ask-sage-usage-api
- collection_type: open
  name: Ask Sage Server Admin User Information API
  slug: open-ask-sage-user-information-api
- collection_type: open
  name: Ask Sage Server Admin User Management API
  slug: open-ask-sage-user-management-api
- collection_type: open
  name: Ask Sage Server Admin Utilities API
  slug: open-ask-sage-utilities-api
- collection_type: open
  name: Ask Sage Server Admin Widgets API
  slug: open-ask-sage-widgets-api
- collection_type: open
  name: Ask Sage Server Admin Workbooks API
  slug: open-ask-sage-workbooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/ask-sage/plans/ask-sage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ask-sage-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/capabilities/ask-sage-capability-edges.yml
  title: Ask Sage Business Capability Map
  type: CapabilityMap
  url: capabilities/ask-sage-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/overlays/ask-sage-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ask-sage-server-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.asksage.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.asksage.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asksage.ai/docs/v1/api-documentation/api-documentation.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.asksage.ai/docs/v1/api-documentation/api-endpoints.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asksage.ai/docs/v1/asksage-platform/getting-started/getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://docs.asksage.ai/docs/v1/support.html
- group: company
  title: ''
  type: Blog
  url: https://www.asksage.ai/company/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ask-Sage
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asksage.ai/how-to-buy/
- group: start
  title: ''
  type: SignUp
  url: https://chat.asksage.ai/
- group: start
  title: ''
  type: Login
  url: https://chat.asksage.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asksage.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asksage.ai/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.asksage.ai/use-cases/compliance/
- group: build
  href: https://artifacts.apis.io/ask-sage/packages/ask-sage-packages.yml
  title: ''
  type: Packages
  url: packages/ask-sage-packages.yml
- group: build
  href: https://artifacts.apis.io/ask-sage/packages/ask-sage-packages.yml
  title: ''
  type: SDKs
  url: packages/ask-sage-packages.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/mcp/ask-sage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ask-sage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/llms/ask-sage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ask-sage-llms.txt
- group: design
  href: https://artifacts.apis.io/ask-sage/conformance/ask-sage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ask-sage-conformance.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/errors/ask-sage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ask-sage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/lifecycle/ask-sage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ask-sage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/conventions/ask-sage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ask-sage-conventions.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/components/ask-sage-components.yml
  title: ''
  type: Components
  url: components/ask-sage-components.yml
- group: design
  href: https://artifacts.apis.io/ask-sage/data-model/ask-sage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ask-sage-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ask-sage/security/ask-sage-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ask-sage-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ask-sage/security/ask-sage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ask-sage-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ask-sage/agentic-access/ask-sage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ask-sage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ask-sage/authentication/ask-sage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ask-sage-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/ask-sage/terms/ask-sage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ask-sage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/privacy/ask-sage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ask-sage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ask-sage/eligibility/ask-sage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ask-sage-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ask-sage/ai-preferences/ask-sage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ask-sage-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ask-sage/data-license/ask-sage-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ask-sage-data-license.yml
created: '2026-07-17'
description: Ask Sage is a secure, government- and defense-grade generative AI platform that gives regulated organizations access to a broad catalog of commercial and open large language models behind a strict compliance boundary (FedRAMP High, DoD Impact Level 5/6, CMMC, NIST 800-53, GDPR). Beyond chat, it offers retrieval over private datasets, agents and an Agent Builder, plugins, a Deep Agent, and Model Context Protocol (MCP) integrations for Microsoft 365, GitHub, and Box. The platform is exposed through two REST APIs — a Server API for core AI operations (models, completions, agents, datasets, training) and a User API for authentication, API keys, and dataset management — plus OpenAI-, Anthropic-, and Gemini-style compatibility endpoints and an official Python client.
finops:
- has_sources: true
  method: derived
  name: Ask Sage Finops
  primary_unit: ''
  service_category: ''
  slug: ask-sage-finops
  template: true
image: https://www.asksage.ai/wp-content/uploads/2021/06/3_WHT.png
layout: provider
modified: '2026-07-18'
name: Ask Sage
nav: Providers
network: true
overview: 'Ask Sage publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Admin API, Agent Builder API, Allocation API, and 30 more. Tagged areas include Company, Artificial Intelligence, Generative AI, LLM, and Government.


  The Ask Sage catalog on APIs.io includes 1 Spectral governance ruleset.


  Ask Sage''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Ask Sage Plans Pricing
  plan_count: 0
  slug: ask-sage-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Ask Sage API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 14
  slug: ask-sage-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 13.3
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.8
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 48.5
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ask-sage/ask-sage-2026-07-25T201421.png
security:
- kind: authentication
  name: Ask Sage Authentication
  slug: ask-sage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ask Sage Domain Security
  slug: ask-sage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ask Sage Trust Center
  slug: ask-sage-trust-center
  summary_line: FedRAMP, GDPR
skill_count: 2
skills:
- name: Query a model with a private dataset (RAG)
  slug: ask-sage-query-with-dataset
- name: Run an Ask Sage agent
  slug: ask-sage-run-agent
slug: ask-sage
tags:
- Company
- Artificial Intelligence
- Generative AI
- LLM
- Government
- Defense
- Compliance
- FedRAMP
website: https://www.asksage.ai/
---
