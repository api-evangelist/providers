---
access_model:
  confidence: medium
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 217
  human_in_the_loop: 7
  name: Coder Agentic Access
  operation_count: 482
  slug: coder-agentic-access
  summary_line: 482 operations · 217 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Endpoints for creating, retrieving, updating, and managing workspace lifecycle including autostart schedules, time-to-live settings, dormancy controls, ACLs, and real-time monitoring via server-sent e
  name: Coder Workspaces API
  slug: workspaces-api
- description: Endpoints for creating, listing, updating, and archiving workspace templates and template versions within organizations; supports examples, daily active user metrics, and version management.
  name: Coder Templates API
  slug: templates-api
- description: Endpoints for user management including creation, authentication, SSH key management, API token/key lifecycle, role assignment, organization membership, and OIDC/GitHub OAuth integration.
  name: Coder Users API
  slug: users-api
- description: Endpoints for workspace agent lifecycle, authentication (AWS/Azure/GCP instance identity), PTY terminal access, container management, listening-port enumeration, log streaming, and WireGuard/Tailnet c
  name: Coder Workspace Agents API
  slug: agents-api
- description: 'Enterprise-only endpoints covering OAuth2 provider management, licensing and entitlements, group and RBAC management, AI spending budgets, organization-level IdP sync, provisioner key management, and '
  name: Coder Enterprise API
  slug: enterprise-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Agents API from Coder — 28 operation(s) for agents.
  name: Coder Agents API
  slug: coder-agents-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The AI Providers API from Coder — 2 operation(s) for ai providers.
  name: Coder AI Providers API
  slug: coder-ai-providers-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Applications API from Coder — 2 operation(s) for applications.
  name: Coder Applications API
  slug: coder-applications-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Audit API from Coder — 2 operation(s) for audit.
  name: Coder Audit API
  slug: coder-audit-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Authorization API from Coder — 7 operation(s) for authorization.
  name: Coder Authorization API
  slug: coder-authorization-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Builds API from Coder — 9 operation(s) for builds.
  name: Coder Builds API
  slug: coder-builds-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Chats API from Coder — 20 operation(s) for chats.
  name: Coder Chats API
  slug: coder-chats-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Debug API from Coder — 14 operation(s) for debug.
  name: Coder Debug API
  slug: coder-debug-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Enterprise API from Coder — 67 operation(s) for enterprise.
  name: Coder Enterprise API
  slug: coder-enterprise-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Files API from Coder — 2 operation(s) for files.
  name: Coder Files API
  slug: coder-files-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The General API from Coder — 10 operation(s) for general.
  name: Coder General API
  slug: coder-general-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Git API from Coder — 3 operation(s) for git.
  name: Coder Git API
  slug: coder-git-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The InitScript API from Coder — 1 operation(s) for initscript.
  name: Coder InitScript API
  slug: coder-initscript-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Insights API from Coder — 5 operation(s) for insights.
  name: Coder Insights API
  slug: coder-insights-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Members API from Coder — 7 operation(s) for members.
  name: Coder Members API
  slug: coder-members-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Notifications API from Coder — 13 operation(s) for notifications.
  name: Coder Notifications API
  slug: coder-notifications-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Organizations API from Coder — 4 operation(s) for organizations.
  name: Coder Organizations API
  slug: coder-organizations-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The PortSharing API from Coder — 1 operation(s) for portsharing.
  name: Coder PortSharing API
  slug: coder-portsharing-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Prebuilds API from Coder — 1 operation(s) for prebuilds.
  name: Coder Prebuilds API
  slug: coder-prebuilds-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Provisioning API from Coder — 1 operation(s) for provisioning.
  name: Coder Provisioning API
  slug: coder-provisioning-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Secrets API from Coder — 2 operation(s) for secrets.
  name: Coder Secrets API
  slug: coder-secrets-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Templates API from Coder — 33 operation(s) for templates.
  name: Coder Templates API
  slug: coder-templates-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Users API from Coder — 28 operation(s) for users.
  name: Coder Users API
  slug: coder-users-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The WorkspaceProxies API from Coder — 1 operation(s) for workspaceproxies.
  name: Coder WorkspaceProxies API
  slug: coder-workspaceproxies-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The Workspaces API from Coder — 20 operation(s) for workspaces.
  name: Coder Workspaces API
  slug: coder-workspaces-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The AI Gateway API from Coder — 5 operation(s) for ai gateway.
  name: Coder AI Gateway API
  slug: coder-ai-gateway-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The MCP API from Coder — 7 operation(s) for mcp.
  name: Coder MCP API
  slug: coder-mcp-api
- baseURL: https://coder.example.com/api/v2
  baseurl_source: declared
  description: The TemplateBuilder API from Coder — 5 operation(s) for templatebuilder.
  name: Coder Template Builder API
  slug: coder-templatebuilder-api
artifact_total: 83
collections:
- collection_type: open
  name: Coder Agents API
  slug: open-coder-agents-api
- collection_type: open
  name: Coder Agents AI Bridge API
  slug: open-coder-ai-bridge-api
- collection_type: open
  name: Coder Agents AI Providers API
  slug: open-coder-ai-providers-api
- collection_type: open
  name: Coder Agents Applications API
  slug: open-coder-applications-api
- collection_type: open
  name: Coder Agents Audit API
  slug: open-coder-audit-api
- collection_type: open
  name: Coder Agents Authorization API
  slug: open-coder-authorization-api
- collection_type: open
  name: Coder Agents Builds API
  slug: open-coder-builds-api
- collection_type: open
  name: Coder Agents Chats API
  slug: open-coder-chats-api
- collection_type: open
  name: Coder Agents Debug API
  slug: open-coder-debug-api
- collection_type: open
  name: Coder Agents Enterprise API
  slug: open-coder-enterprise-api
- collection_type: open
  name: Coder Agents Files API
  slug: open-coder-files-api
- collection_type: open
  name: Coder Agents General API
  slug: open-coder-general-api
- collection_type: open
  name: Coder Agents Git API
  slug: open-coder-git-api
- collection_type: open
  name: Coder Agents InitScript API
  slug: open-coder-initscript-api
- collection_type: open
  name: Coder Agents Insights API
  slug: open-coder-insights-api
- collection_type: open
  name: Coder Agents Members API
  slug: open-coder-members-api
- collection_type: open
  name: Coder Agents Notifications API
  slug: open-coder-notifications-api
- collection_type: open
  name: Coder Agents Organizations API
  slug: open-coder-organizations-api
- collection_type: open
  name: Coder Agents PortSharing API
  slug: open-coder-portsharing-api
- collection_type: open
  name: Coder Agents Prebuilds API
  slug: open-coder-prebuilds-api
- collection_type: open
  name: Coder Agents Provisioning API
  slug: open-coder-provisioning-api
- collection_type: open
  name: Coder Agents Secrets API
  slug: open-coder-secrets-api
- collection_type: open
  name: Coder Agents Tasks API
  slug: open-coder-tasks-api
- collection_type: open
  name: Coder Agents Templates API
  slug: open-coder-templates-api
- collection_type: open
  name: Coder Agents Users API
  slug: open-coder-users-api
- collection_type: open
  name: Coder Agents WorkspaceProxies API
  slug: open-coder-workspaceproxies-api
- collection_type: open
  name: Coder Agents Workspaces API
  slug: open-coder-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/coder/capabilities/coder-capability-edges.yml
  title: Coder Business Capability Map
  type: CapabilityMap
  url: capabilities/coder-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coder/agentic-access/coder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coder/security/coder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coder/security/coder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coder/security/coder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coder-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coder/authentication/coder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coder-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coder.com
- group: docs
  title: ''
  type: Documentation
  url: https://coder.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coderhq
- group: other
  title: ''
  type: X
  url: https://x.com/coderhq
- group: company
  title: ''
  type: Blog
  url: https://coder.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://coder.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://coder.com/pricing
- group: build
  title: ''
  type: CLI
  url: https://coder.com/docs/reference/cli
- group: commercial
  href: https://artifacts.apis.io/coder/plans/coder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coder/rate-limits/coder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coder/finops/coder-finops.yml
  title: ''
  type: FinOps
  url: finops/coder-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/coder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/claudecode.nvim
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/xum
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/acp-go-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/agent-tty
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/cursor-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/registry
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/ai-tokenizer
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/messaging-and-positioning
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/ai-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coder/superblink-events
created: '2026-06-12'
description: Coder is a self-hosted and cloud platform for remote cloud development environments (CDEs) and AI coding agents, where workspaces are defined using Terraform and connected via a secure WireGuard tunnel. It serves individual developers and enterprises in industries such as automotive, finance, government, and technology, providing governed, reproducible workspaces with IDE integrations for VS Code, JetBrains, Cursor, and others. Coder exposes a comprehensive REST API (v2) covering workspaces, templates, users, organizations, agents, and enterprise management, with a published Swagger 2.0 specification. SDKs include a built-in Go client (codersdk) and a Terraform provider; a CLI with 40+ subcommands is also available for full programmatic control.
examples:
- key_count: 7
  name: Coder Create Workspace Example
  slug: coder-create-workspace-example
- key_count: 27
  name: Coder Get Template Example
  slug: coder-get-template-example
- key_count: 13
  name: Coder Get User Example
  slug: coder-get-user-example
- key_count: 26
  name: Coder Get Workspace Example
  slug: coder-get-workspace-example
- key_count: 2
  name: Coder List Workspaces Example
  slug: coder-list-workspaces-example
finops:
- has_sources: true
  method: generated
  name: Coder Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: coder-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coder.png
json_schemas:
- name: AuditLog
  property_count: 19
  slug: coder-auditlog
- name: Organization
  property_count: 9
  slug: coder-organization
- name: Template
  property_count: 35
  slug: coder-template
- name: TemplateVersion
  property_count: 14
  slug: coder-templateversion
- name: User
  property_count: 15
  slug: coder-user
- name: Workspace
  property_count: 33
  slug: coder-workspace
- name: WorkspaceAgent
  property_count: 33
  slug: coder-workspaceagent
- name: WorkspaceBuild
  property_count: 25
  slug: coder-workspacebuild
jsonld:
- class_count: 40
  name: Coder Context
  property_count: 48
  slug: coder-context
layout: provider
modified: '2026-06-12'
name: Coder
nav: Providers
network: true
overview: 'Coder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Agents API, AI Providers API, Applications API, and 30 more. Tagged areas include Developer Tools, Remote Development, Cloud Development Environments, AI Agents, and Infrastructure.


  The Coder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coder''s developer surface includes authentication, documentation, engineering blog, changelog, pricing, CLI, and 24 more developer resources.'
plans:
- name: Coder Plans Pricing
  plan_count: 2
  slug: coder-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Coder Rate Limits
  slug: coder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Coder — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: coder-jsonschema-spectral-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 9.8
    contract_quality: 57.7
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 35.7
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 28
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/coder/coder-2026-06-20T174705.png
security:
- kind: authentication
  name: Coder Authentication
  slug: coder-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coder Domain Security
  slug: coder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coder Vulnerability Disclosure
  slug: coder-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Coder Trust Center
  slug: coder-trust-center
  summary_line: SOC 2
slug: coder
tags:
- Developer Tools
- Remote Development
- Cloud Development Environments
- AI Agents
- Infrastructure
- Workspace
website: https://coder.com
---
