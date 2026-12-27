---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 4
  name: PlanOps AI Agentic Access
  operation_count: 284
  slug: planops-ai-agentic-access
  summary_line: 284 operations · 148 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'Anonymous Streamable HTTP MCP server that lets AI assistants search PlanOps documentation, workflows and agent tasks and run the free construction tools: RAMS review, Health and Safety File handover s'
  name: PlanOps MCP Server
  slug: planops-mcp-server
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: connector-catalogue endpoints
  name: PlanOps AI Connector Catalogue API
  slug: planops-ai-connector-catalogue-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Document Management** Manage construction documents including drawings, specifications, contracts, and other project files. Features: - Upload and store documents with automatic metadata extraction '
  name: PlanOps AI Documents API
  slug: planops-ai-documents-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: email-templates endpoints
  name: PlanOps AI Email Templates API
  slug: planops-ai-email-templates-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: external-systems endpoints
  name: PlanOps AI External Systems API
  slug: planops-ai-external-systems-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Forms & Data Collection** Create, issue, and manage structured forms for data collection. Features: - Create form templates with customizable fields - Version control for form schemas - Issue forms '
  name: PlanOps AI Forms API
  slug: planops-ai-forms-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Meeting Management** Manage construction project meetings and minutes. Features: - Schedule and track meetings - Record meeting minutes and action items - Link meetings to tasks and documents'
  name: PlanOps AI Meetings API
  slug: planops-ai-meetings-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Organization Management** Manage organization settings and team members. Features: - View and update organization details - Manage team member roles and permissions - Configure organization-wide set'
  name: PlanOps AI Organizations API
  slug: planops-ai-organizations-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Programme Management** Manage construction programmes and schedules. Features: - Create and track programme milestones - Link programme items to tasks - Monitor programme progress'
  name: PlanOps AI Programme API
  slug: planops-ai-programme-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Project Defaults** Configure default settings and templates for projects. Features: - Set default document categories and tags - Configure default task templates - Manage project-level presets'
  name: PlanOps AI Project Defaults API
  slug: planops-ai-project-defaults-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Project Management** Manage construction projects and their settings. Features: - Create and configure projects - Manage project team members and permissions - Set project-level defaults and configu'
  name: PlanOps AI Projects API
  slug: planops-ai-projects-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: public-access endpoints
  name: PlanOps AI Public Access API
  slug: planops-ai-public-access-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: public-forms endpoints
  name: PlanOps AI Public Forms API
  slug: planops-ai-public-forms-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: public-pages endpoints
  name: PlanOps AI Public Pages API
  slug: planops-ai-public-pages-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: public-permits endpoints
  name: PlanOps AI Public Permits API
  slug: planops-ai-public-permits-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: public-reports endpoints
  name: PlanOps AI Public Reports API
  slug: planops-ai-public-reports-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: public-shares endpoints
  name: PlanOps AI Public Shares API
  slug: planops-ai-public-shares-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: qr-codes endpoints
  name: PlanOps AI Qr Codes API
  slug: planops-ai-qr-codes-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Report Generation** Generate and manage construction project reports. Features: - Create reports from templates - AI-assisted report generation - Export reports in multiple formats - Schedule automa'
  name: PlanOps AI Reports API
  slug: planops-ai-reports-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Search & Discovery** Search across all project content including documents, tasks, and forms. Features: - Full-text search with relevance ranking - Filter by document type, date, author, and more - '
  name: PlanOps AI Search API
  slug: planops-ai-search-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Task Management** Create, assign, and track tasks within construction projects. Features: - Create tasks with titles, descriptions, and due dates - Assign tasks to team members - Track task status a'
  name: PlanOps AI Tasks API
  slug: planops-ai-tasks-api
- baseURL: https://api.planops.ai
  baseurl_source: declared
  description: '**Virtual Documents** Manage virtual document templates and instances. Features: - Create virtual document templates - Generate virtual documents from templates - Manage virtual document lifecycle'
  name: PlanOps AI Virtual Documents API
  slug: planops-ai-virtual-documents-api
artifact_total: 41
asyncapis:
- description: ''
  name: Planops Ai Webhooks
  slug: planops-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/planops-ai/integrations/planops-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/planops-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/planops-ai/agentic-access/planops-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planops-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/planops-ai/rate-limits/planops-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planops-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/planops-ai/plans/planops-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planops-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/rules/planops-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/planops-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/json-ld/planops-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/planops-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/planops-ai/vocabulary/planops-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planops-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/planops-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/asyncapi/planops-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/planops-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/data-model/planops-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planops-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/conventions/planops-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/planops-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/conventions/planops-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planops-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://planops.ai/trust
- group: operate
  href: https://artifacts.apis.io/planops-ai/lifecycle/planops-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/planops-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/lifecycle/planops-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planops-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/errors/planops-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planops-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planops-ai/conformance/planops-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planops-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/planops-ai/llms/planops-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planops-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/planops-ai/well-known/planops-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planops-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/planops-ai/hosts/planops-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planops-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/planops-ai/vendors/planops-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planops-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://planops.ai/trust/security
- group: other
  title: ''
  type: Leadership
  url: https://planops.ai/insights/topics/leadership
- group: auth
  href: https://artifacts.apis.io/planops-ai/authentication/planops-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planops-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/planops-ai/security/planops-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planops-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/planops-ai/security/planops-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planops-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planops.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.planops.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.planops.ai/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.planops.ai/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.planops.ai/guides/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://planops.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.planops.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.planops.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planops.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planops.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.planops.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://planops.ai/trust
- group: company
  title: ''
  type: About
  url: https://planops.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://planops.ai/contact
- group: other
  title: ''
  type: X-AICatalog
  url: https://planops.ai/.well-known/ai-catalog.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://planops.ai/trust/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://planops.ai/trust/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://planops.ai/trust/privacy
created: '2026-12-24'
description: PlanOps AI (PlanOps AI Limited) is project management for UK construction. Free tools handle everyday site paperwork with no account - a RAMS review, a Health and Safety File / handover schedule, drawing revision comparison and daily plant checks - and the platform joins up the whole project with specialist AI agents and assistants. Developers get a REST API at api.planops.ai, authenticated with Clerk-issued JWTs and described by a published OpenAPI 3.1 document, plus an anonymous remote MCP server at mcp.planops.ai that exposes its documentation and free construction tools to AI assistants.
image: https://planops.ai/logo-cropped.svg
json_schemas:
- name: DocumentCreate
  property_count: 62
  slug: planops-ai-document-create
- name: Document
  property_count: 70
  slug: planops-ai-document
- name: OrgDocumentCreate
  property_count: 62
  slug: planops-ai-org-document-create
- name: ProjectCreate
  property_count: 56
  slug: planops-ai-project-create
- name: Project
  property_count: 74
  slug: planops-ai-project
- name: VirtualDocument
  property_count: 66
  slug: planops-ai-virtual-document
jsonld:
- class_count: 120
  name: Planops Ai Context
  property_count: 485
  slug: planops-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.planops.ai over streamable HTTP; 16 tools listed.
  name: PlanOps MCP server
  slug: ai-planops-planops
modified: '2026-12-24'
name: PlanOps AI
nav: Providers
network: true
overview: 'PlanOps AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Connector Catalogue API, Documents API, Email Templates API, and 19 more. Tagged areas include Company, Construction, Project Management, Health and Safety, and AI Agents.


  The PlanOps AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PlanOps AI''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 38 more developer resources.'
plans:
- name: PlanOps AI Plans Pricing
  plan_count: 9
  slug: planops-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: PlanOps AI Rate Limits
  slug: planops-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PlanOps AI API Rules
  rule_count: 57
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 21
  slug: planops-ai-rules
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.42
      facet: regulatory
      mean: 12.1
      score: 34.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 64.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.98
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 50.6
    discoverability: 86.7
    operational_transparency: 66.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: PlanOps AI Authentication
  slug: planops-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PlanOps AI Domain Security
  slug: planops-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: PlanOps AI Trust Center
  slug: planops-ai-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: planops-ai-manage-project-documents
  slug: planops-ai-manage-project-documents
  url: https://artifacts.apis.io/planops-ai/skills/planops-ai-manage-project-documents.md
- name: planops-ai-programme-tasks
  slug: planops-ai-programme-tasks
  url: https://artifacts.apis.io/planops-ai/skills/planops-ai-programme-tasks.md
- name: planops-ai-project-reports
  slug: planops-ai-project-reports
  url: https://artifacts.apis.io/planops-ai/skills/planops-ai-project-reports.md
slug: planops-ai
tags:
- Company
- Construction
- Project Management
- Health and Safety
- AI Agents
- MCP
- United Kingdom
- Document Management
website: https://planops.ai/
---
