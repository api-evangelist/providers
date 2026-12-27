---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Weavz Agentic Access
  operation_count: 72
  slug: weavz-io-agentic-access
  summary_line: 72 operations · 49 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Execute integration actions
  name: Weavz Actions API
  slug: weavz-io-actions-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: API key management
  name: Weavz API Keys API
  slug: weavz-io-api-keys-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Human Gates policies and approval requests for guarded action execution
  name: Weavz Approvals API
  slug: weavz-io-approvals-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Short-lived human viewer access for hosted computer sessions
  name: Weavz Computer Sessions API
  slug: weavz-io-computer-sessions-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Hosted connection flow
  name: Weavz Connect API
  slug: weavz-io-connect-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Connection management for integrations
  name: Weavz Connections API
  slug: weavz-io-connections-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: End user management and connect portal
  name: Weavz End Users API
  slug: weavz-io-end-users-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Saved parameter presets for actions and triggers
  name: Weavz Input Partials API
  slug: weavz-io-input-partials-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Integration metadata and property resolution
  name: Weavz Integrations API
  slug: weavz-io-integrations-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: MCP server and tool management
  name: Weavz MCP Servers API
  slug: weavz-io-mcp-servers-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Optional reusable task instructions in personal and shared workspace libraries.
  name: Weavz Skills API
  slug: weavz-io-skills-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Enable and manage triggers
  name: Weavz Triggers API
  slug: weavz-io-triggers-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Manage integration instances on workspaces
  name: Weavz Workspace Integrations API
  slug: weavz-io-workspace-integrations-api
- baseURL: https://platform.weavz.io
  baseurl_source: declared
  description: Workspace management for tenant, environment, or project isolation
  name: Weavz Workspaces API
  slug: weavz-io-workspaces-api
artifact_total: 31
asyncapis:
- description: ''
  name: Weavz Io Webhooks
  slug: weavz-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/weavz-io/capabilities/weavz-io-capability-edges.yml
  title: Weavz Business Capability Map
  type: CapabilityMap
  url: capabilities/weavz-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weavz-io/agentic-access/weavz-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weavz-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/weavz-io/plans/weavz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weavz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/rules/weavz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/weavz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/json-ld/weavz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weavz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/weavz-io/vocabulary/weavz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weavz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/weavz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/asyncapi/weavz-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/weavz-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/data-model/weavz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weavz-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/weavz-io/cli/weavz-io-cli.yml
  title: ''
  type: CLI
  url: cli/weavz-io-cli.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/conventions/weavz-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/weavz-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/conventions/weavz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weavz-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/weavz-io/authentication/weavz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weavz-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/errors/weavz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weavz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weavz-io/conformance/weavz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weavz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weavz-io/llms/weavz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weavz-io-llms.txt
- group: other
  href: https://artifacts.apis.io/weavz-io/hosts/weavz-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weavz-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/weavz-io/vendors/weavz-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weavz-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/weavz-io/security/weavz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weavz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weavz.io/
- group: docs
  title: ''
  type: Documentation
  url: https://weavz.io/docs/guides
- group: docs
  title: ''
  type: APIReference
  url: https://weavz.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://weavz.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://weavz.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://weavz.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weavz.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weavz.io/privacy
- group: build
  title: ''
  type: SDKs
  url: https://weavz.io/sdks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weavz
created: '2026-11-28'
description: Weavz provides a platform for AI agents to integrate with a wide range of applications through MCP tools, templates, and SDKs. It offers API access, customizable workflows, and a developer portal with documentation, pricing, and support resources. The service targets SaaS founders, developers, and enterprises looking to embed AI-driven automation into their products.
image: https://weavz.io/og/weavz-agent-tools-social-20261114.png?v=20260622-2
json_schemas:
- name: ApprovalPolicyInput
  property_count: 22
  slug: weavz-io-approval-policy-input
- name: ApprovalPolicy
  property_count: 26
  slug: weavz-io-approval-policy
- name: ApprovalRequest
  property_count: 40
  slug: weavz-io-approval-request
- name: ConnectSession
  property_count: 13
  slug: weavz-io-connect-session
- name: McpServer
  property_count: 17
  slug: weavz-io-mcp-server
- name: WorkspaceIntegration
  property_count: 18
  slug: weavz-io-workspace-integration
jsonld:
- class_count: 34
  name: Weavz Io Context
  property_count: 158
  slug: weavz-io-context
layout: provider
modified: '2026-11-28'
name: Weavz
nav: Providers
network: true
overview: 'Weavz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Actions API, API Keys API, Approvals API, and 11 more. Tagged areas include Artificial Intelligence, Integration, Platform, Software-as-a-Service, and Automation.


  The Weavz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Weavz''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Weavz Plans Pricing
  plan_count: 3
  slug: weavz-io-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Weavz API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: weavz-io-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Weavz Authentication
  slug: weavz-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Weavz Domain Security
  slug: weavz-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: weavz-io-create-connect-session
  slug: weavz-io-create-connect-session
  url: https://artifacts.apis.io/weavz-io/skills/weavz-io-create-connect-session.md
- name: weavz-io-enable-and-test-trigger
  slug: weavz-io-enable-and-test-trigger
  url: https://artifacts.apis.io/weavz-io/skills/weavz-io-enable-and-test-trigger.md
- name: weavz-io-fetch-integration-properties
  slug: weavz-io-fetch-integration-properties
  url: https://artifacts.apis.io/weavz-io/skills/weavz-io-fetch-integration-properties.md
- name: weavz-io-manage-workspace-integrations
  slug: weavz-io-manage-workspace-integrations
  url: https://artifacts.apis.io/weavz-io/skills/weavz-io-manage-workspace-integrations.md
slug: weavz-io
tags:
- Artificial Intelligence
- Integration
- Platform
- Software-as-a-Service
- Automation
- Company
website: https://weavz.io/
---
