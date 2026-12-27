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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Crescendo Agentic Access
  operation_count: 17
  slug: crescendo-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- baseURL: https://platform.crescendo.ai
  baseurl_source: declared
  description: Model Context Protocol (MCP) endpoints.
  name: Crescendo MCP API
  slug: crescendo-mcp-api
- baseURL: https://platform.crescendo.ai
  baseurl_source: declared
  description: Tenant-scoped provisioning resources.
  name: Crescendo Provisioning API
  slug: crescendo-provisioning-api
- baseURL: https://platform.crescendo.ai
  baseurl_source: declared
  description: Reporting-friendly exports (cursor pagination).
  name: Crescendo Reporting API
  slug: crescendo-reporting-api
- baseURL: https://platform.crescendo.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Service metadata and health.
  name: Crescendo Service API
  slug: crescendo-service-api
- baseURL: https://platform.crescendo.ai
  baseurl_source: declared
  description: Upload recordings for VOC processing.
  name: Crescendo VOC API
  slug: crescendo-voc-api
artifact_total: 18
collections:
- collection_type: open
  name: Crescendo Platform MCP API
  slug: open-crescendo-mcp-api
- collection_type: open
  name: Crescendo Platform MCP Provisioning API
  slug: open-crescendo-provisioning-api
- collection_type: open
  name: Crescendo Platform MCP Reporting API
  slug: open-crescendo-reporting-api
- collection_type: open
  name: Crescendo Platform MCP Service API
  slug: open-crescendo-service-api
- collection_type: open
  name: Crescendo Platform MCP VOC API
  slug: open-crescendo-voc-api
common:
- group: other
  href: https://artifacts.apis.io/crescendo/capabilities/crescendo-capability-edges.yml
  title: Crescendo Business Capability Map
  type: CapabilityMap
  url: capabilities/crescendo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/crescendo/overlays/crescendo-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crescendo-platform-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.crescendo.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.crescendo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.crescendo.ai/api-reference/introduction
- group: start
  title: ''
  type: Quickstart
  url: https://docs.crescendo.ai/quickstart
- group: agent
  href: https://artifacts.apis.io/crescendo/llms/crescendo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crescendo-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.crescendo.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.crescendo.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crescendo.ai/policies/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crescendo.ai/policies/privacy
- group: company
  title: ''
  type: Website
  url: https://www.crescendo.ai
- group: agent
  href: https://artifacts.apis.io/crescendo/mcp/crescendo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crescendo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crescendo/authentication/crescendo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crescendo-authentication.yml
- group: agent
  href: https://artifacts.apis.io/crescendo/agentic-access/crescendo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crescendo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crescendo/security/crescendo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crescendo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/crescendo/conventions/crescendo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crescendo-conventions.yml
- group: design
  href: https://artifacts.apis.io/crescendo/errors/crescendo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crescendo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crescendo/conformance/crescendo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crescendo-conformance.yml
- group: design
  href: https://artifacts.apis.io/crescendo/lifecycle/crescendo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crescendo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crescendo/data-model/crescendo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crescendo-data-model.yml
- group: design
  href: https://artifacts.apis.io/crescendo/components/crescendo-components.yml
  title: ''
  type: Components
  url: components/crescendo-components.yml
- group: agent
  href: https://artifacts.apis.io/crescendo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.crescendo.ai/guides/diy-ai
- group: commercial
  href: https://artifacts.apis.io/crescendo/terms/crescendo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crescendo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crescendo/privacy/crescendo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crescendo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crescendo/eligibility/crescendo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crescendo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crescendo/ai-preferences/crescendo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crescendo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crescendo/data-license/crescendo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crescendo-data-license.yml
created: '2026-07-17'
description: Crescendo is an AI-native customer experience (CX) platform that unifies AI agents for chat, voice, email, and messaging with quality assurance, workforce management, and business insights. The Crescendo Platform API (OpenAPI 3.1) is a tenant-scoped HTTP API for provisioning tenant configuration and documents, exporting assistant and voice-of-customer (VOC) conversations for reporting with cursor pagination, uploading audio recordings for asynchronous VOC processing, and driving assistants through a hosted Model Context Protocol (MCP) bots server over Streamable HTTP. Authentication is a tenant-scoped bearer API key. Crescendo is backed by General Catalyst and Trinity Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crescendo.png
layout: provider
mcp_servers:
- description: Remote MCP server at platform.crescendo.ai over HTTP; 1 tool listed.
  name: Crescendo MCP Server
  slug: crescendo-bots
modified: '2026-07-18'
name: Crescendo
nav: Providers
network: true
overview: 'Crescendo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including MCP API, Provisioning API, Reporting API, and 2 more. Tagged areas include Company, Customer Experience, Customer Service, Artificial Intelligence, and AI Agents.


  The Crescendo catalog on APIs.io includes 1 Spectral governance ruleset.


  Crescendo''s developer surface includes documentation, API reference, quickstart, engineering blog, support, authentication, and 23 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Crescendo API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 1
  slug: crescendo-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.59
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 55.9
    developer_ergonomics: 57.6
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/crescendo/crescendo-2026-07-25T210727.png
security:
- kind: authentication
  name: Crescendo Authentication
  slug: crescendo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Crescendo Domain Security
  slug: crescendo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Export Crescendo conversations for reporting
  slug: crescendo-export-reporting
  url: https://artifacts.apis.io/crescendo/skills/crescendo-export-reporting.md
- name: Manage Crescendo provisioning documents
  slug: crescendo-manage-provisioning
  url: https://artifacts.apis.io/crescendo/skills/crescendo-manage-provisioning.md
- name: Process a VOC recording with Crescendo
  slug: crescendo-voc-recording
  url: https://artifacts.apis.io/crescendo/skills/crescendo-voc-recording.md
slug: crescendo
tags:
- Company
- Customer Experience
- Customer Service
- Artificial Intelligence
- AI Agents
- Contact Center
- Conversational AI
- Voice of Customer
- MCP
- Platform
- Automation
website: https://www.crescendo.ai
---
