---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Microsoft 365 Copilot Agentic Access
  operation_count: 66
  slug: microsoft-365-copilot-agentic-access
  summary_line: 66 operations · 33 acting
api_count: 2
apis:
- description: Microsoft Copilot Studio allows developers to create, customize, and extend Copilot experiences with custom plugins and connectors to integrate business-specific data and workflows.
  name: Microsoft Copilot Studio API
  slug: microsoft-copilot-studio-api
- description: API for extending Microsoft 365 Copilot with custom skills, plugins, and connectors to integrate third-party services and enterprise data sources.
  name: Microsoft 365 Copilot Extensibility API
  slug: microsoft-365-copilot-extensibility-api
- description: Azure OpenAI Service provides REST API access to OpenAI's language models, which power Microsoft 365 Copilot's AI capabilities with enterprise-grade security and compliance.
  name: Azure OpenAI Service API
  slug: azure-openai-service-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Connectors API from Microsoft 365 Copilot — 3 operation(s) for connectors.
  name: Microsoft 365 Copilot Connectors API
  slug: microsoft-365-copilot-connectors-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The External Items API from Microsoft 365 Copilot — 1 operation(s) for external items.
  name: Microsoft 365 Copilot External Items API
  slug: microsoft-365-copilot-external-items-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Search API from Microsoft 365 Copilot — 1 operation(s) for search.
  name: Microsoft 365 Copilot Search API
  slug: microsoft-365-copilot-search-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The User Content API from Microsoft 365 Copilot — 4 operation(s) for user content.
  name: Microsoft 365 Copilot User Content API
  slug: microsoft-365-copilot-user-content-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.aiInteractionHistory API from Microsoft 365 Copilot — 2 operation(s) for copilot.aiinteractionhistory.
  name: Microsoft 365 Copilot Copilot.ai Interaction History API
  slug: microsoft-365-copilot-copilot-aiinteractionhistory-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.aiUser API from Microsoft 365 Copilot — 11 operation(s) for copilot.aiuser.
  name: Microsoft 365 Copilot Copilot.ai User API
  slug: microsoft-365-copilot-copilot-aiuser-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.copilotAdmin API from Microsoft 365 Copilot — 8 operation(s) for copilot.copilotadmin.
  name: Microsoft 365 Copilot Copilot.copilot Admin API
  slug: microsoft-365-copilot-copilot-copilotadmin-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.copilotReportRoot API from Microsoft 365 Copilot — 4 operation(s) for copilot.copilotreportroot.
  name: Microsoft 365 Copilot Copilot.copilot Report Root API
  slug: microsoft-365-copilot-copilot-copilotreportroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.copilotRoot.Actions API from Microsoft 365 Copilot — 1 operation(s) for copilot.copilotroot.actions.
  name: Microsoft 365 Copilot Copilot.copilot Root.Actions API
  slug: microsoft-365-copilot-copilot-copilotroot-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The copilot.copilotRoot API from Microsoft 365 Copilot — 1 operation(s) for copilot.copilotroot.
  name: Microsoft 365 Copilot Copilot.copilot Root API
  slug: microsoft-365-copilot-copilot-copilotroot-api
artifact_total: 59
collections:
- collection_type: open
  name: Microsoft 365 Copilot (Microsoft Graph) Connectors API
  slug: open-microsoft-365-copilot-connectors-api
- collection_type: open
  name: Microsoft 365 Copilot (Microsoft Graph) Connectors External Items API
  slug: open-microsoft-365-copilot-external-items-api
- collection_type: open
  name: Microsoft 365 Copilot (Microsoft Graph) Connectors Search API
  slug: open-microsoft-365-copilot-search-api
- collection_type: open
  name: Microsoft 365 Copilot (Microsoft Graph) Connectors User Content API
  slug: open-microsoft-365-copilot-user-content-api
- collection_type: open
  name: Microsoft 365 Copilot (Microsoft Graph)
  slug: open-microsoft-365-copilot
common:
- group: other
  href: https://artifacts.apis.io/microsoft-365-copilot/capabilities/microsoft-365-copilot-capability-edges.yml
  title: Microsoft 365 Copilot Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-365-copilot-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/rules/microsoft-365-copilot-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-365-copilot-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/json-ld/microsoft-365-copilot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-365-copilot-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/vocabulary/microsoft-365-copilot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-365-copilot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/data-model/microsoft-365-copilot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-365-copilot-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-365-copilot/changelog/microsoft-365-copilot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-365-copilot-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/conventions/microsoft-365-copilot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-365-copilot-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/lifecycle/microsoft-365-copilot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-365-copilot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/errors/microsoft-365-copilot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-365-copilot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365-copilot/conformance/microsoft-365-copilot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-365-copilot-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365-copilot/overlays/microsoft-365-copilot-copilot-aiinteractionhistory-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-365-copilot-copilot-aiinteractionhistory-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-365-copilot/llms/microsoft-365-copilot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-365-copilot-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-365-copilot/well-known/microsoft-365-copilot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-365-copilot-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-365-copilot/well-known/microsoft-365-copilot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-365-copilot-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365-copilot/hosts/microsoft-365-copilot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-365-copilot-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-365-copilot/integrations/microsoft-365-copilot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-365-copilot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365-copilot/vendors/microsoft-365-copilot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-365-copilot-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-365-copilot/packages/microsoft-365-copilot-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-365-copilot-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-365-copilot/security/microsoft-365-copilot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-365-copilot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365-copilot/security/microsoft-365-copilot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-365-copilot-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-365-copilot/plans/microsoft-365-copilot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-365-copilot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-365-copilot/rate-limits/microsoft-365-copilot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-365-copilot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-365-copilot/finops/microsoft-365-copilot-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-365-copilot-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-365-copilot/agentic-access/microsoft-365-copilot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-365-copilot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365-copilot/security/microsoft-365-copilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-365-copilot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365-copilot/authentication/microsoft-365-copilot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-365-copilot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365-copilot/scopes/microsoft-365-copilot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-365-copilot-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: company
  title: ''
  type: Blog
  url: https://www.microsoft.com/en-us/microsoft-365/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/skills-for-copilot-studio
- group: commercial
  href: https://artifacts.apis.io/microsoft-365-copilot/terms/microsoft-365-copilot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-365-copilot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365-copilot/eligibility/microsoft-365-copilot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-365-copilot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-365-copilot/ai-preferences/microsoft-365-copilot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-365-copilot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-365-copilot/data-license/microsoft-365-copilot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-365-copilot-data-license.yml
created: '2024-01-15'
description: Microsoft 365 Copilot is an AI-powered productivity tool that combines large language models (LLMs) with Microsoft 365 apps and business data to enhance creativity, productivity, and skills across Microsoft 365 applications.
finops:
- has_sources: true
  method: derived
  name: Microsoft 365 Copilot Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-365-copilot-finops
  template: true
image: https://www.microsoft.com/en-us/microsoft-365/copilot/copilot-logo.png
json_schemas:
- name: microsoft.graph.aiInteraction
  property_count: 16
  slug: microsoft-365-copilot-microsoft-graph-ai-interaction
- name: microsoft.graph.aiUser
  property_count: 4
  slug: microsoft-365-copilot-microsoft-graph-ai-user
- name: microsoft.graph.callAiInsight
  property_count: 9
  slug: microsoft-365-copilot-microsoft-graph-call-ai-insight
- name: microsoft.graph.copilotAdmin
  property_count: 4
  slug: microsoft-365-copilot-microsoft-graph-copilot-admin
- name: microsoft.graph.copilotPackageDetail
  property_count: 38
  slug: microsoft-365-copilot-microsoft-graph-copilot-package-detail
- name: copilotRoot
  property_count: 5
  slug: microsoft-365-copilot-microsoft-graph-copilot-root
jsonld:
- class_count: 46
  name: Microsoft 365 Copilot Context
  property_count: 65
  slug: microsoft-365-copilot-context
layout: provider
modified: '2026-05-19'
name: Microsoft 365 Copilot
nav: Providers
network: true
overview: 'Microsoft 365 Copilot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Connectors API, External Items API, Search API, and 10 more. Tagged areas include Artificial Intelligence, Copilot, Enterprise, LLM, and Microsoft 365.


  The Microsoft 365 Copilot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft 365 Copilot''s developer surface includes getting-started guide, changelog, documentation, authentication, developer portal, support, engineering blog, and 41 more developer resources.'
plans:
- name: Microsoft 365 Copilot Plans Pricing
  plan_count: 0
  slug: microsoft-365-copilot-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Microsoft 365 Copilot Rate Limits
  slug: microsoft-365-copilot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Microsoft 365 Copilot API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 4
  slug: microsoft-365-copilot-rules
scopes:
- name: Microsoft 365 Copilot Scopes
  scope_count: 7
  slug: microsoft-365-copilot-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.6
  coverage:
    artifact_dirs: 42
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 69.1
    discoverability: 85.7
    operational_transparency: 61.9
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-365-copilot/microsoft-365-copilot-2026-06-20T185342.png
security:
- kind: authentication
  name: Microsoft 365 Copilot Authentication
  slug: microsoft-365-copilot-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft 365 Copilot Domain Security
  slug: microsoft-365-copilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft 365 Copilot Vulnerability Disclosure
  slug: microsoft-365-copilot-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft 365 Copilot Trust Center
  slug: microsoft-365-copilot-trust-center
  summary_line: GDPR
skill_count: 31
skills:
- name: add-action
  slug: add-action
- name: add-adaptive-card
  slug: add-adaptive-card
- name: add-generative-answers
  slug: add-generative-answers
- name: add-global-variable
  slug: add-global-variable
- name: add-knowledge
  slug: add-knowledge
- name: add-node
  slug: add-node
- name: add-other-agents
  slug: add-other-agents
- name: analyze-evals
  slug: analyze-evals
- name: chat-directline
  slug: chat-directline
- name: chat-sdk
  slug: chat-sdk
- name: chat-with-agent
  slug: chat-with-agent
- name: clone-agent
  slug: clone-agent
- name: create-eval-set
  slug: create-eval-set
- name: create-eval
  slug: create-eval
- name: detect-mode
  slug: detect-mode
- name: directline-chat
  slug: directline-chat
- name: edit-action
  slug: edit-action
- name: edit-agent
  slug: edit-agent
- name: edit-triggers
  slug: edit-triggers
- name: int-patterns
  slug: int-patterns
- name: int-project-context
  slug: int-project-context
- name: int-reference
  slug: int-reference
- name: list-kinds
  slug: list-kinds
- name: list-topics
  slug: list-topics
slug: microsoft-365-copilot
tags:
- Artificial Intelligence
- Copilot
- Enterprise
- LLM
- Microsoft 365
- Natural Language Processing
- Productivity
website: https://www.microsoft.com/
---
