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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 56
  human_in_the_loop: 0
  name: Indykite Agentic Access
  operation_count: 88
  slug: indykite-agentic-access
  summary_line: 88 operations · 56 acting
api_count: 2
apis:
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Application Agent Credential management
  name: Indykite Application Agent Credentials API
  slug: indykite-application-agent-credentials-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Application Agent CRUD operations
  name: Indykite Application Agents API
  slug: indykite-application-agents-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Application and agent management
  name: Indykite Applications API
  slug: indykite-applications-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: KBAC and ContX IQ Policies CRUD operations
  name: Indykite Authorization Policies API
  slug: indykite-authorization-policies-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Capture REST API represents the service interface for data capture.
  name: Indykite Capture API
  slug: indykite-capture-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: ContX IQ API supports CRUD operations on IKG which cooperates with authorization engine.
  name: Indykite ContX IQ API
  slug: indykite-contx-iq-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: The Deprecated API from Indykite — 2 operation(s) for deprecated.
  name: Indykite Deprecated API
  slug: indykite-deprecated-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Entity Matching Pipeline configuration
  name: Indykite Entity Matching API
  slug: indykite-entity-matching-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Event Sink configuration
  name: Indykite Event Sinks API
  slug: indykite-event-sinks-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: External Data Resolver configuration
  name: Indykite External Data Resolver API
  slug: indykite-external-data-resolver-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Knowledge Query management
  name: Indykite Knowledge Queries API
  slug: indykite-knowledge-queries-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: MCP Servers configuration
  name: Indykite MCP Servers API
  slug: indykite-mcp-servers-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Organization operations
  name: Indykite Organizations API
  slug: indykite-organizations-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Project CRUD operations
  name: Indykite Projects API
  slug: indykite-projects-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Service Account Credential management
  name: Indykite Service Account Credentials API
  slug: indykite-service-account-credentials-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Service Account CRUD operations
  name: Indykite Service Accounts API
  slug: indykite-service-accounts-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Token introspection configuration
  name: Indykite Token Introspect API
  slug: indykite-token-introspect-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Trust Score Profile management
  name: Indykite Trust Score API
  slug: indykite-trust-score-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: Authorization API implemented according to AuthZEN specification.
  name: Indykite Auth ZEN API
  slug: indykite-auth-zen-api
- baseURL: https://us.api.indykite.com
  baseurl_source: declared
  description: DataSchema enables customers to define their own data models within the Identity Knowledge Graph (IKG)
  name: Indykite Data Schema API
  slug: indykite-data-schema-api
arazzos:
- description: Upsert nodes and a relationship into the Identity Knowledge Graph, then ask AuthZEN/KBAC whether a subject may act on a resource.
  name: Capture graph data then make an authorization decision
  slug: indykite-capture-and-authorize
- description: Create a project, an application and an application agent, then mint an AppAgent credential for data-plane calls.
  name: Provision an IndyKite project and AppAgent credential
  slug: indykite-provision-project-appagent
artifact_total: 58
asyncapis:
- description: ''
  name: Indykite Event Sinks Webhooks
  slug: indykite-event-sinks-webhooks
collections:
- collection_type: open
  name: Config REST Application Agent Credentials API
  slug: open-indykite-application-agent-credentials-api
- collection_type: open
  name: Config REST Application Agent Credentials Application Agents API
  slug: open-indykite-application-agents-api
- collection_type: open
  name: Config REST Application Agent Credentials Applications API
  slug: open-indykite-applications-api
- collection_type: open
  name: Config REST Application Agent Credentials Authorization Policies API
  slug: open-indykite-authorization-policies-api
- collection_type: open
  name: Config REST Application Agent Credentials AuthZEN API
  slug: open-indykite-authzen-api
- collection_type: open
  name: Config REST Application Agent Credentials Capture API
  slug: open-indykite-capture-api
- collection_type: open
  name: Config REST Application Agent Credentials ContX IQ API
  slug: open-indykite-contx-iq-api
- collection_type: open
  name: Config REST Application Agent Credentials DataSchema API
  slug: open-indykite-dataschema-api
- collection_type: open
  name: Config REST Application Agent Credentials Deprecated API
  slug: open-indykite-deprecated-api
- collection_type: open
  name: Config REST Application Agent Credentials Entity Matching API
  slug: open-indykite-entity-matching-api
- collection_type: open
  name: Config REST Application Agent Credentials EntityMatching API
  slug: open-indykite-entitymatching-api
- collection_type: open
  name: Config REST Application Agent Credentials Event Sinks API
  slug: open-indykite-event-sinks-api
- collection_type: open
  name: Config REST Application Agent Credentials External Data Resolver API
  slug: open-indykite-external-data-resolver-api
- collection_type: open
  name: Config REST Application Agent Credentials Knowledge Queries API
  slug: open-indykite-knowledge-queries-api
- collection_type: open
  name: Config REST Application Agent Credentials MCP Servers API
  slug: open-indykite-mcp-servers-api
- collection_type: open
  name: Config REST Application Agent Credentials Organizations API
  slug: open-indykite-organizations-api
- collection_type: open
  name: Config REST Application Agent Credentials Projects API
  slug: open-indykite-projects-api
- collection_type: open
  name: Config REST Application Agent Credentials Service Account Credentials API
  slug: open-indykite-service-account-credentials-api
- collection_type: open
  name: Config REST Application Agent Credentials Service Accounts API
  slug: open-indykite-service-accounts-api
- collection_type: open
  name: Config REST Application Agent Credentials Token Introspect API
  slug: open-indykite-token-introspect-api
- collection_type: open
  name: Config REST Application Agent Credentials Trust Score API
  slug: open-indykite-trust-score-api
common:
- group: other
  href: https://artifacts.apis.io/indykite/capabilities/indykite-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/indykite-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://indykite.com
- group: other
  href: https://artifacts.apis.io/indykite/overlays/indykite-config-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/indykite-config-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/indykite/security/indykite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indykite-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/indykite/agentic-access/indykite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indykite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/indykite/authentication/indykite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indykite-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.indykite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.indykite.com/
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.indykite.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.indykite.com/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://forum.indykite.com/
- group: company
  title: ''
  type: Blog
  url: https://www.indykite.ai/blog/all
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indykite
- group: start
  title: ''
  type: SignUp
  url: https://us.hub.indykite.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indykite.ai/subscription-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indykite.ai/privacy
- group: start
  title: ''
  type: Sandbox
  url: https://us.hub.indykite.com/
- group: operate
  href: https://artifacts.apis.io/indykite/changelog/indykite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/indykite-changelog.yml
- group: build
  href: https://artifacts.apis.io/indykite/packages/indykite-packages.yml
  title: ''
  type: Packages
  url: packages/indykite-packages.yml
- group: build
  href: https://artifacts.apis.io/indykite/packages/indykite-packages.yml
  title: ''
  type: SDKs
  url: packages/indykite-packages.yml
- group: design
  href: https://artifacts.apis.io/indykite/conventions/indykite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/indykite-conventions.yml
- group: design
  href: https://artifacts.apis.io/indykite/errors/indykite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indykite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indykite/data-model/indykite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indykite-data-model.yml
- group: design
  href: https://artifacts.apis.io/indykite/conformance/indykite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indykite-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.indykite.com/
- group: auth
  href: https://artifacts.apis.io/indykite/security/indykite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/indykite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/indykite/security/indykite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indykite-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.indykite.ai/responsible-disclosure-policy
- group: design
  href: https://artifacts.apis.io/indykite/lifecycle/indykite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/indykite-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/indykite/mcp/indykite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/indykite-mcp.yml
- group: agent
  href: https://artifacts.apis.io/indykite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/indykite/llms/indykite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indykite-llms.txt
- group: design
  href: https://artifacts.apis.io/indykite/asyncapi/indykite-event-sinks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/indykite-event-sinks-webhooks.yml
- group: design
  href: https://artifacts.apis.io/indykite/arazzo/indykite-provision-project-appagent.yml
  title: ''
  type: Arazzo
  url: arazzo/indykite-provision-project-appagent.yml
- group: design
  href: https://artifacts.apis.io/indykite/arazzo/indykite-capture-and-authorize.yml
  title: ''
  type: Arazzo
  url: arazzo/indykite-capture-and-authorize.yml
- group: commercial
  href: https://artifacts.apis.io/indykite/terms/indykite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/indykite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/indykite/privacy/indykite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indykite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/indykite/compliance/indykite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/indykite-compliance.yml
- group: other
  href: https://artifacts.apis.io/indykite/eligibility/indykite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/indykite-eligibility.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/indykite/skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/indykite/intent-agent
created: '2026-07-17'
description: IndyKite is the runtime control layer for agentic AI. Its enterprise platform applies trust, context, and runtime control across organizational data so autonomous AI agents can act securely, continuously injecting live signals — identity, provenance, freshness, sensitivity, and compliance status — into AI actions and access decisions at the moment they occur. The platform is built on an Identity Knowledge Graph (IKG) and delivers Knowledge-Based Access Control (KBAC), AuthZEN-based authorization, ContX IQ contextual queries, entity matching, and a hosted regional Model Context Protocol (MCP) server. IndyKite exposes a REST API (Capture, DataSchema, ContX IQ, AuthZEN, Entity Matching) and a Config API for managing organizations, projects, applications, app agents, service accounts, authorization policies, knowledge queries, event sinks, and MCP servers, plus a Go SDK and a Terraform provider. Added to the API Evangelist network via the speedinvest portfolio and enriched from
  the provider's public OpenAPI and documentation.
image: https://docs.indykite.com/img/indykite.svg
layout: provider
mcp_servers:
- description: Remote MCP server at eu.mcp.indykite.com over HTTP; 6 tools listed.
  name: Indykite MCP Server
  slug: indykite
modified: '2026-09-16'
name: Indykite
nav: Providers
network: true
overview: 'Indykite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Application Agent Credentials API, Application Agents API, Applications API, and 17 more. Tagged areas include Company, Identity, Authorization, Access Control, and Knowledge Graph.


  The Indykite catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Indykite''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 34 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Indykite API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 17
  slug: indykite-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 50.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.34
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 68.7
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/indykite/indykite-2026-07-25T222343.png
security:
- kind: authentication
  name: Indykite Authentication
  slug: indykite-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Indykite Domain Security
  slug: indykite-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Indykite Vulnerability Disclosure
  slug: indykite-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Indykite Trust Center
  slug: indykite-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO 27001, HIPAA, GDPR, EU-U.S. Data Privacy Framework
skill_count: 7
skills:
- name: indykite-authzen-evaluation
  slug: indykite-authzen-evaluation
- name: indykite-authzen-kbac-policies
  slug: indykite-authzen-kbac-policies
- name: indykite-authzen-search-resource
  slug: indykite-authzen-search-resource
- name: indykite-capture-upsert-nodes
  slug: indykite-capture-upsert-nodes
- name: indykite-capture-upsert-relationships
  slug: indykite-capture-upsert-relationships
- name: indykite-ciq-read
  slug: indykite-ciq-read
- name: indykite-mcp-server
  slug: indykite-mcp-server
slug: indykite
tags:
- Company
- Identity
- Authorization
- Access Control
- Knowledge Graph
- AI Agents
- MCP
- Security
- AuthZEN
website: https://indykite.com
---
